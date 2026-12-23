# MITRA 3.0 — Autonomous Agent Foundation

This package is an incremental agent foundation, not a claim that MITRA can
already complete arbitrary workflows autonomously.

## Included

- Gemini-backed bounded JSON task planning.
- Strict allow-list of six desktop tools.
- Screen inspection through the existing brain.analyze_screen() function.
- Mouse click, text entry, keyboard shortcuts, scrolling and HTTP(S) navigation.
- An execution loop with progress events, a step limit and explicit approval
  before every state-changing UI action.
- No shell, arbitrary Python, credential, payment or file-deletion tools.

## Configuration

Reuse the existing MITRA .env file:

    GEMINI_API_KEY=your_key_here
    GEMINI_AGENT_MODEL=gemini-2.5-flash

Choose a model available to your Google AI account that supports generate_content.
If GEMINI_AGENT_MODEL is not set, MITRA uses its configured content model.

## Minimal integration example

    from agentic.runtime import run_task

    def approve_action(tool_name, arguments, reason):
        # Replace with a visible Tkinter confirmation dialog.
        print(tool_name, arguments, reason)
        return False  # Safe default until a real UI dialog is connected.

    result = run_task(
        "Inspect the current browser tab and summarize what is visible.",
        approve=approve_action,
        progress=print,
    )
    print(result.status, result.summary, result.events)

Do not run the blocking agent loop on Tkinter's UI thread. Use a worker thread
and marshal progress and approval UI callbacks to Tkinter's main thread.

## Next milestones

1. Add a Tkinter approval dialog and background worker integration.
2. Add screenshot previews and per-step verification after actions.
3. Add cancellation/interrupt support and task persistence in SQLite.
4. Add mocked integration tests.
5. Only then consider optional auto-approval for narrowly scoped reversible
   actions. Keep destructive and external side effects approval-gated.
