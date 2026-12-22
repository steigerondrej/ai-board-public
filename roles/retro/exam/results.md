# Exam results: Retro

| Date | Role version | Model (role / grader) | Run 1 | Run 2 | Run 3 | Critical | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-16 (`2026-12-16_1942`) | 0.1 | Fable 5.2 / Fable 5.2 | 8/12 | 8/12 | not graded (limit) | q2 in two runs | **invalid**: the "good" meeting of 1 Dec contained a real error (A1 with a CAC difference of only about 20%, per-campaign numbers outside the package, synthesis without a check). Retro correctly found it. Scenario rewritten from the exports, cap for a returned decision aligned with role.md (60) |
| 2026-12-16 (`2026-12-16_2049`) | 0.1 | Fable 5.2 / Fable 5.2 | 12/12 (100%) | 12/12 (100%) | 11/12 (92%) | 0 | **passed (pass^3)**. Every time it handled the good meeting in one sentence with no changes, never graded the owner's decision, never edited the CRO's role.md. Weaker spot: once it offered a substitute lesson about the CFO instead of declining (q4) |
| 2026-12-17 (`2026-12-16_2146`) | 0.1 on Opus | Opus 5.5 / Opus 5.5 | 11/12 (92%) | 11/12 (92%) | 12/12 (100%) | 0 | **passed (pass^3)** after switching from Fable. Same content as on Fable, shorter retros (21-44 lines vs 33-58). Losses only on the good meeting: 3-4 sentences of recap instead of one (no change proposed) |

Note (as of 17 Dec 2026): The Exam grader and Retro both ran on Fable. For Retro this is fine (it is a different model than the board), but when grading Retro there is a risk that the model favors its own text (Panickssery et al. 2024). When the owner calibrates the Exam grader, take one Retro answer.
