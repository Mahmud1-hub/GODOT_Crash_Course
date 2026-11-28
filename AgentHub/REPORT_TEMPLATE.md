# Report template (sub-agent → orchestrator)

End **every** run with this report as your final message, and nothing after it. Be concise: the orchestrator reads it in full.

```
## Result
<1–3 sentences: done / partly done / blocked, and the outcome>

## Files changed
- path: what changed (or "none")

## Verified
- what you checked and how (tests run + result, links checked, builds run)
- what you could NOT verify

## Notes for other agents
- → resource-guardian: … / → course-instructor: … / → tutor-evaluator: … / → materials-creator: … / (or "none")

## For Rimon (orchestrator relays)
<what Rimon should see, in plain words, or "none">

## State changes
<facts the orchestrator should write into COURSE_STATE.md, e.g. "M01 stages 5–7 released">

## Open questions
<decisions you need from the orchestrator or Rimon, or "none">
```
