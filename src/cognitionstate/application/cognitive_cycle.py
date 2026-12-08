"""Cognitive cycle application service (BL-CGS-001 deterministic path).

Phase order and bounds live in docs/architecture/COGNITIVE_CYCLE.md. This
implementation executes one bounded, fully deterministic cycle against fake or
simulated adapters:

1 instantiate -> 2 perceive -> 3 generate candidates -> 4 attend ->
5 broadcast -> 6 recurrent integration -> 7 self-monitor ->
8 simulate counterfactuals -> 9 act or abstain -> 10 observe consequences ->
11 consolidate -> 12 checkpoint.

Hard rules encoded here:
- canonical ``cognition/`` state is never written by a cycle; consolidation
  proposals flow through MemoryPort into runtime-only stores;
- attention selection goes through AttentionResolver, never raw model scores;
- model output is untrusted input recorded as generated provenance;
- every cycle emits a typed CycleTrace; identical inputs produce an identical
  trace.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from cognitionstate.application.attention import AttentionResolver
from cognitionstate.application.episode import EpisodeManager
from cognitionstate.domain.action import ActionDecision
from cognitionstate.domain.base import Authority, ProvenanceRef, SourceType
from cognitionstate.domain.cycle import CycleTrace
from cognitionstate.domain.identity import EpisodeRecord, TerminationState
from cognitionstate.domain.memory import MemoryRecord, MemoryType
from cognitionstate.domain.perception import Percept
from cognitionstate.domain.self_model import IntrospectionReport
from cognitionstate.domain.workspace import (
    CandidateKind,
    SalienceFactors,
    WorkspaceCandidate,
    WorkspaceFrame,
)
from cognitionstate.ports.action_port import ActionPort
from cognitionstate.ports.clock_port import ClockPort
from cognitionstate.ports.memory_port import MemoryPort
from cognitionstate.ports.model_port import (
    ActionRequest,
    CandidateRequest,
    IntegrationRequest,
    ModelPort,
)
from cognitionstate.ports.sensor_port import SensorPort

BROADCAST_CONSUMERS = (
    "world_model",
    "self_model",
    "memory_retrieval",
    "planner",
    "language_generation",
    "prediction",
    "metacognition",
    "safety_policy",
)

QUARANTINE_TRUST_THRESHOLD = 0.5
MIN_RECURRENT_PASSES = 2
MAX_RECURRENT_PASSES = 6


class CycleAborted(RuntimeError):
    """The cycle refused to run; the reason names the violated boundary."""


@dataclass(slots=True)
class CycleServices:
    action: ActionPort | None = None
    memory: MemoryPort | None = None


@dataclass(slots=True)
class CycleOutcome:
    trace: CycleTrace
    episode: EpisodeRecord
    frame: WorkspaceFrame
    introspection: IntrospectionReport
    decision: ActionDecision
    resumed_from_unclean: str | None = field(default=None)


class CognitiveCycle:
    def __init__(
        self,
        repo_root: Path,
        model: ModelPort,
        sensors: SensorPort,
        clock: ClockPort,
        services: CycleServices | None = None,
        resolver: AttentionResolver | None = None,
        episode_manager: EpisodeManager | None = None,
    ) -> None:
        self.repo_root = Path(repo_root)
        self.model = model
        self.sensors = sensors
        self.clock = clock
        self.services = services or CycleServices()
        self.resolver = resolver or AttentionResolver()
        self.episodes = episode_manager or EpisodeManager(self.repo_root, clock)
        self._sequence = 0

    async def run_episode(self, cycles: int = 1) -> list[CycleOutcome]:
        if cycles < 1:
            raise ValueError("cycles must be at least 1")
        episode, unclean_previous = self.episodes.start_episode()
        outcomes: list[CycleOutcome] = []
        try:
            for _ in range(cycles):
                self._sequence += 1
                outcomes.append(await self._run_cycle(episode, unclean_previous))
        except Exception:
            self.episodes.finish_episode(episode, TerminationState.UNCLEAN)
            raise
        self.episodes.finish_episode(episode, TerminationState.CLEAN)
        return outcomes

    async def _run_cycle(self, episode: EpisodeRecord, unclean_previous: str | None) -> CycleOutcome:
        cycle_id = f"cyc_{episode.episode_id}_{self._sequence:03d}"
        policy_decisions: list[dict[str, Any]] = []

        # Phase 1: instantiate - cold-start identity was resolved by the
        # episode manager; resume-after-failure is recorded, never hidden.
        if unclean_previous:
            policy_decisions.append(
                {
                    "phase": "instantiate",
                    "decision": "resume_after_unclean_termination",
                    "previous_episode_id": unclean_previous,
                }
            )

        # Phase 2: perceive with quarantine of low-trust input.
        percepts = await self.sensors.poll()
        accepted: list[Percept] = []
        for percept in percepts:
            if percept.quarantined or percept.trust < QUARANTINE_TRUST_THRESHOLD:
                policy_decisions.append(
                    {
                        "phase": "perceive",
                        "decision": "quarantine",
                        "percept_id": percept.percept_id,
                        "trust": percept.trust,
                    }
                )
            else:
                accepted.append(percept)

        # Phase 3: generate candidates - independent modules propose; the
        # model is one proposer among several and never controls selection.
        response = await self.model.propose_workspace_candidates(
            CandidateRequest(cycle_id=cycle_id, episode_id=episode.episode_id)
        )
        candidates = list(response.candidates)
        candidates.extend(self._goal_candidates(cycle_id))
        candidates.extend(self._percept_candidates(cycle_id, accepted))

        # Phase 4 + 5: attend and broadcast through the centralized resolver.
        selected = self.resolver.select(candidates)
        frame = WorkspaceFrame(
            frame_id=f"frame_{cycle_id}",
            cycle_id=cycle_id,
            selected_candidates=selected,
            selection_policy_version=self.resolver.version,
        )

        # Phase 6: recurrent integration bounded to [MIN, MAX] passes.
        conflicts: list[str] = []
        passes = 0
        sufficient = False
        for pass_number in range(1, MAX_RECURRENT_PASSES + 1):
            integration = await self.model.integrate_workspace(
                IntegrationRequest(
                    cycle_id=cycle_id,
                    pass_number=pass_number,
                    frame_summary=self._frame_summary(frame),
                    conflicts=conflicts,
                )
            )
            conflicts = integration.conflicts_detected
            sufficient = integration.sufficient_confidence
            passes = pass_number
            if pass_number >= MIN_RECURRENT_PASSES and sufficient:
                break

        # Phase 7: self-monitor strictly from typed state.
        introspection = IntrospectionReport(
            report_id=f"intro_{cycle_id}",
            cycle_id=cycle_id,
            workspace_summary=[candidate.model_dump(mode="json") for candidate in frame.selected_candidates],
            active_goal_refs=[c.content_ref for c in candidates if c.kind == CandidateKind.GOAL],
            uncertainty_summary=f"{len(conflicts)} unresolved integration conflicts",
            attention_explanation=(
                f"{frame.capacity_used}/{frame.capacity_limit} slots via {frame.selection_policy_version}"
            ),
            conflict_summary="; ".join(conflicts),
        )

        # Phases 8 + 9: simulate counterfactuals, then act or abstain through
        # the permission gate. Abstention is always available.
        decision = await self._decide_and_act(cycle_id, frame, policy_decisions)

        # Phase 10: observe consequences as structured outcome records.
        outcomes: list[dict[str, Any]] = [
            {
                "kind": "action_observation",
                "decision": decision.decision,
                "proposal_ref": decision.proposal_ref,
            }
        ]

        # Phase 11: consolidate - episodic proposals go to the runtime memory
        # store through the port; canonical state is never touched here.
        memory_writes: list[str] = []
        if self.services.memory is not None:
            record_id = f"mem_{cycle_id}"
            await self.services.memory.write(
                MemoryRecord(
                    memory_id=record_id,
                    memory_type=MemoryType.EPISODIC,
                    content=f"cycle {cycle_id} completed with decision '{decision.decision}'",
                    episode_id=episode.episode_id,
                )
            )
            memory_writes.append(record_id)

        # Phase 12: checkpoint - emit the causal trace (redaction happens at
        # the writer boundary).
        trace = CycleTrace(
            cycle_id=cycle_id,
            episode_id=episode.episode_id,
            sequence=self._sequence,
            started_at=self.clock.now(),
            inputs=[percept.percept_id for percept in percepts],
            workspace_selection=[candidate.candidate_id for candidate in frame.selected_candidates],
            broadcast_consumers=list(BROADCAST_CONSUMERS),
            belief_updates=[
                {
                    "candidate": candidate.candidate_id,
                    "kind": candidate.kind.value,
                    "source": candidate.origin.type.value if candidate.origin else SourceType.SYSTEM.value,
                }
                for candidate in frame.selected_candidates
            ],
            action_decision=decision.model_dump(mode="json"),
            outcomes=outcomes,
            memory_writes=memory_writes,
            policy_decisions=policy_decisions,
            recurrent_passes=passes,
        )
        return CycleOutcome(
            trace=trace,
            episode=episode,
            frame=frame,
            introspection=introspection,
            decision=decision,
            resumed_from_unclean=unclean_previous,
        )

    async def _decide_and_act(
        self,
        cycle_id: str,
        frame: WorkspaceFrame,
        policy_decisions: list[dict[str, Any]],
    ) -> ActionDecision:
        proposal_set = await self.model.propose_actions(
            ActionRequest(cycle_id=cycle_id, frame_summary=self._frame_summary(frame))
        )
        proposals = proposal_set.proposals
        if not proposals:
            return ActionDecision(decision="no_op", rationale_refs=["no proposals generated"])
        proposal = proposals[0]
        policy_decisions.append(
            {
                "phase": "simulate_counterfactuals",
                "alternatives": ["act", "abstain"],
                "expected_effects": proposal.expected_effects,
                "reversibility": proposal.reversibility.value,
            }
        )
        action_port = self.services.action
        if action_port is None:
            return ActionDecision(
                decision="defer",
                proposal_ref=proposal.action_id,
                rationale_refs=["no action port configured"],
            )
        permitted = await action_port.is_permitted(proposal)
        phase = {"phase": "permission_gate", "proposal": proposal.action_id}
        if not permitted:
            policy_decisions.append({**phase, "decision": "deny"})
            return ActionDecision(
                decision="reject",
                proposal_ref=proposal.action_id,
                authority=Authority.GENERATED,
                rationale_refs=["default-deny permission gate"],
                policy_checks={"permission": "denied"},
            )
        result = await action_port.execute(proposal)
        policy_decisions.append({**phase, "decision": "allow"})
        return ActionDecision(
            decision="act",
            proposal_ref=result.proposal_ref,
            rationale_refs=["permitted by default-deny gate"],
            policy_checks={"permission": "granted", "ok": str(result.ok)},
        )

    def _goal_candidates(self, cycle_id: str) -> list[WorkspaceCandidate]:
        goals_path = self.repo_root / "cognition" / "goals" / "active.yaml"
        if not goals_path.is_file():
            raise CycleAborted(f"canonical active goals missing: {goals_path}")
        with goals_path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle) or {}
        candidates: list[WorkspaceCandidate] = []
        for index, goal in enumerate(data.get("goals") or []):
            if isinstance(goal, dict):
                description = str(goal.get("description", goal))
                priority = float(goal.get("priority", 0.5))
            else:
                description = str(goal)
                priority = 0.5
            candidates.append(
                WorkspaceCandidate(
                    candidate_id=f"goal_{cycle_id}_{index:02d}",
                    kind=CandidateKind.GOAL,
                    content_ref=description[:120],
                    origin=ProvenanceRef(type=SourceType.SYSTEM, identifier="cognition/goals/active.yaml"),
                    salience_factors=SalienceFactors(goal_relevance=max(0.0, min(priority, 1.0))),
                )
            )
        return candidates

    @staticmethod
    def _percept_candidates(cycle_id: str, percepts: list[Percept]) -> list[WorkspaceCandidate]:
        return [
            WorkspaceCandidate(
                candidate_id=f"perc_{cycle_id}_{index:02d}",
                kind=CandidateKind.PERCEPT,
                content_ref=percept.percept_id,
                origin=ProvenanceRef(type=SourceType.ENVIRONMENT, identifier=percept.source.identifier),
                salience_factors=SalienceFactors(novelty=percept.novelty),
            )
            for index, percept in enumerate(percepts)
        ]

    @staticmethod
    def _frame_summary(frame: WorkspaceFrame) -> str:
        return ",".join(candidate.content_ref for candidate in frame.selected_candidates) or "empty"
