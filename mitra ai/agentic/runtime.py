"""Bounded observe/plan/approve/act loop for MITRA 3.0."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable
from .planner import plan_task
from .policy import requires_approval
from .tools import execute_tool

@dataclass
class AgentRunResult:
    goal: str
    status: str
    summary: str
    events: list[dict[str, Any]] = field(default_factory=list)

def run_task(goal: str, *, approve: Callable[[str, dict[str, Any], str], bool],
             progress: Callable[[str], None] | None = None, max_steps: int = 8) -> AgentRunResult:
    """Plan and execute a bounded task; never silently approve UI mutations."""
    notify = progress or (lambda _message: None)
    try:
        plan = plan_task(goal)
    except Exception as exc:
        return AgentRunResult(goal, "planning_failed", str(exc))
    result = AgentRunResult(goal, "completed", plan.summary)
    notify(plan.summary)
    if len(plan.steps) > max_steps:
        return AgentRunResult(goal, "blocked", "Plan exceeded the configured step limit.")
    for index, step in enumerate(plan.steps, 1):
        notify(f"Step {index}/{len(plan.steps)}: {step.reason or step.tool}")
        if requires_approval(step.tool):
            try:
                accepted = bool(approve(step.tool, step.arguments, step.reason))
            except Exception as exc:
                result.status = "approval_error"
                result.events.append({"step": index, "tool": step.tool, "error": str(exc)})
                break
            if not accepted:
                result.status = "cancelled"
                result.events.append({"step": index, "tool": step.tool, "status": "approval_denied"})
                break
        try:
            output = execute_tool(step.tool, step.arguments)
            result.events.append({"step": index, "tool": step.tool, "status": "ok", "output": output})
            notify(f"Completed step {index}: {step.tool}")
        except Exception as exc:
            result.status = "step_failed"
            result.events.append({"step": index, "tool": step.tool, "status": "error", "error": str(exc)})
            notify(f"Step {index} failed: {exc}")
            break
    return result
