# Changes

## 2.0.0

Version 2 is a rebuild. None of the version 1 problems, scores or scoring code carries over.

### Why version 1 was retired

An audit of its 360 problems found:

- 20 wrong or contradictory answer keys
- 16 questions that needed data the problem did not give
- 46 duplicates, 21 of which differed only in the company name
- a scorer that credited a bare correct letter on 2 of 360 problems
- hand-written problems that the default run never loaded
- a correct answer that was the longest option in all 58 hand-written problems kept after the audit, and in 88% of the cleaned test split

The published 64% result for Claude 3 Haiku came from that scorer. Disregard it.

### What changed

- 168 computed problems from 42 designs, with named mistakes, replace the 300 template problems.
- 24 open-answer cases with rubrics replace the 60 hand-written multiple-choice problems. Some cases reuse their ideas. `source_id` in `data/v2/judgment.jsonl` says which.
- New scorer with numeric tolerances, unit handling and named mistakes.
- Removed: the leaderboard, the demo app, the old runners and the old generators. They remain in the history at commit dda6a3b.
