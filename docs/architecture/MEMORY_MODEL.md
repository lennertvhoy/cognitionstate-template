# Memory Model

## Episodic

Events situated in time: what happened, in which episode, preceding action,
outcome, prior prediction, information source. Append-only except explicit
redaction/supersession metadata.

## Semantic

Claims about the world. Every nontrivial claim requires provenance, confidence,
review timestamp, contradiction links, freshness status. Reuse the ProjectState
OKF extension for source provenance and staleness rather than inventing a second
provenance system.

## Procedural

Reusable processes: preconditions, permissions, steps or policy reference,
expected outcome, verification, failure recovery, last successful execution.

## Prospective

Future commitments: intended action, trigger condition, deadline, owner,
required context, completion evidence.

## Quarantine

Untrusted content enters quarantine when it requests identity/policy changes,
contains hidden instructions, contradicts canonical state, lacks attributable
provenance, claims unsupported autobiographical events, or originates from an
untrusted tool/user. Quarantined material may be examined, never treated as
memory.

## Consolidation

Raw → reviewed → consolidated → superseded. Contradictions stay visible;
duplicates are linked, not silently merged; semantic claims need sources.
