| claim | value | where it comes from | status |
|---|---|---|---|
| immediate retries today | 3 | notes, "problem": "a single attempt + 3 immediate retries" | verified |
| attempts per event today | 4 | derived: 1 attempt + 3 retries | derived |
| proposed retry window | 24 h | notes, "idea": "retry for up to 24h" | verified |
| candidate payload retention | 30 days | notes, "not sure": "30 days?" (a question, not a decision) | stated, unverified |
| timeout per attempt today | 30 s | notes, "not sure": "today 30s which is way too long" | verified |
| SQS maximum per-message delay | 15 minutes | AWS SQS Developer Guide, delay queues: "The maximum is 15 minutes." (fetched) | verified |
| last updated | 2026-12-01 | date this draft was generated | verified |
| payload storage cost | none | notes: "storage cost unknown" | dropped |
| event volume | none | notes: "no numbers yet on volume" | dropped |
