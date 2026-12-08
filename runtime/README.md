"""Runtime directory contract.

runtime/current/  - git-ignored transient workspace state; never canonical.
runtime/checkpoints/ - bounded episode checkpoints (CGS-003 scope).

Nothing under runtime/ may be promoted to cognition/ or the ProjectState
contract files except through typed application logic plus governance.
"""
