# Termbench v0.1: first free-chat pilot
Date: 2026-12-29.
Fresh signed-out browser sessions; same assignment content, with Gemini rendering extra whitespace. No reference data, feedback or follow-up provided. No explicit tools requested; internal tool use/model routing unobservable. Captured JSON from visible responses, preserving numerical values (Gemini manually transcribed from its JSON tree; formatting normalized). No elapsed model-only time recorded.
- Gemini: Auto, signed out, chat mode. 7/15 fields, 1/5 complete cases.
- ChatGPT: signed out, model version not disclosed. 15/15 fields, 5/5 complete cases.
- DeepSeek and Claude: sign-in wall. Qwen3.7-Plus: submission raised sign-in dialog; no score.
- Both scored using the original scorer; self-test passed (15/15, missing and corrupted answers detected).
- Single consumer-interface runs, not a controlled comparison of model IDs or equivalent inference budgets. Five correlated cases/15 fields, not 15 independent tasks. No generalization to actuarial competence. Repeat with held-out variants before making comparative claims.
