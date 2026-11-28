# Handoff template (orchestrator → sub-agent)

Every delegation prompt uses exactly these headings. Sub-agents start with **no memory of the conversation**, so anything they need must be in the brief or in a file the brief names. Keep it short: give paths, not file contents.

```
## Task
<one or two sentences: what to produce>

## Why / Rimon's words
<the request in Rimon's own words, if relevant>

## Current state (only what matters for this task)
- Week / module / stage: …
- Relevant facts from COURSE_STATE / other agents' reports: …

## Read first (paths only)
- AgentHub/inbox/<agent>.md  (always)
- <specific files>

## Constraints
- Don't git commit or push (the orchestrator does that).
- <scope limits, deadlines, effort limits, "don't change X">

## Return
A report in AgentHub/REPORT_TEMPLATE.md format.
```

**Economy rules for the orchestrator:** delegate only work that needs the agent's specialty or substantial reading/writing. Answer one-line facts already in your context yourself. Batch related work into one delegation instead of several. Never paste large files into a brief.
