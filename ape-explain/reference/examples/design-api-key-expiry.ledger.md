# Claim ledger: API key expiry design (sample)

There is no source document. Every number is the sample's own proposal or a date in its worked example.

| claim | value | where it comes from | status |
|---|---|---|---|
| lifetime of a key | 90 days | sample brief; tagged proposed on the page | assumption |
| overlap for rotation | 14 days | sample brief; tagged proposed on the page | assumption |
| keys per service during the overlap | 2 | sample brief; tagged proposed on the page | assumption |
| key_a1 made | 1 Mar 2027 | worked example | assumption |
| key_a1 ends | 30 May 2027 | derived: 1 Mar 2027 + 90 days | derived |
| key_a1 ends, as sent | 2027-05-30T00:00:00Z | same instant as above | derived |
| rotation window opens | 16 May | derived: 30 May less 14 days; not shown, bounds the 18 May rotation | derived |
| key_b2 made | 18 May 2027 | worked example, inside the window | assumption |
| key_b2 ends | 16 Aug 2027 | derived: 18 May 2027 + 90 days | derived |
| key_b2 ends, as sent | 2027-08-16T00:00:00Z | same instant as above | derived |
| page date in the wireframe | 20 May | worked example | assumption |
| days left on 20 May | 10 days | derived: 30 May less 20 May | derived |
| days left on 10 May | 20 days | derived: 30 May less 10 May | derived |
| key_b2 first used | 19 May | worked example | assumption |
| refused answer | 401 | sample brief | assumption |
| last allowed minute | 29 May, 23:59 | worked example | assumption |
| end instant | 00:00 | worked example | assumption |
| last allowed second | 23:59:59 | worked example | assumption |
| first refused second | 00:00:00 | worked example | assumption |
| cache example times | 23:58, 00:02 | made up, said so in the caption | assumption |
| draft date | 2027-02-10 | sample | assumption |
