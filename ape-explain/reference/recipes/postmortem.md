# Recipe: incident postmortems

A specialised explainer. Read `explainer.md` for the shared rules.

Input: a postmortem URL, file or pasted text.

## First decide which kind of incident this is
- **A causal chain.** One thing led to the next: a trigger, an amplifier, a collapse, a stuck recovery. The mechanism is the story, so figures carry it. Example: `examples/simpledb-outage.src.html`.
- **A decisions incident.** A person or a process made a reasonable-looking choice and the safeguards that should have caught it were missing or broken. Safeguards and their state are the story, so tables and prose carry it, with a figure or two. Example: `examples/postmortem-gitlab-database.src.html`.

Most real postmortems lean one way. Choose before you pick ingredients; the chain shape applied to a decisions incident produces six figures nobody needs.

## Extract first (facts ledger)
| Field | Notes |
|---|---|
| Service, region, date | Goes in the top bar. Omit a year the source omits. |
| Impact | Who, what failed, error codes, durations. Compute spans from timestamps and show the arithmetic is right. |
| Trigger | The first event. |
| Chain | Each link "A caused B". Keep the source's order and wording of cause. |
| Why it did not self-heal | The recovery dependency or missing safeguard. |
| Fix | What humans did, in order. |
| Action items | Verbatim in meaning. |
| Scope | Which customers, region or product surface. If silent, say so. |
| Data loss | Was data lost or corrupted? If silent, show "not stated". |
| Why the mechanism exists | Why does the component that misbehaved behave that way (e.g. why nodes remove themselves)? If the source is silent, give the usual reason as background, with the card note "General background, not from the source.", never as sourced. |
| Unknowns | Detection, exact trigger time, counts, values, lessons. Show each as "not stated in the source". |

## Ingredients (use what this source needs; skip the rest)
Common to both kinds:
1. **Header.** The top bar carries `Postmortem · service · date` (and region if the source gives one). H1 states what happened in plain words. Dek: trigger, what made it worse, why recovery was slow, in one sentence. Fact strip: the two or three numbers that size the incident (time down, data lost, time to recover), each from the source or labelled derived.
2. **The whole story in one row.** Recap strip, three to six boxes in the source's words.
3. **Terms.** A `dl.terms` glossary, or concept cards if the mechanism needs pictures, for what the source assumes: the product, the components, the mechanism that misbehaved. Give general background the card note that says so.
4. **Impact.** Timeline with dimension lines. Events with unknown time get an arrow and "(time not stated)". If the source does not say how the incident was detected, show that as missing.
5. **Action items.** A table or before/after rows, one per item, in the source's words, each tied to the failure it addresses. Say the source does not state whether they were completed, if it does not. Links in the chain with no action item are worth showing as such.
6. **What the postmortem does not say.** `.missing` lines for the questions a reader will ask.
7. **Sources.**

For a causal chain, add:
- **What happened.** Stepper, four to six steps, trigger to user-visible failure, with a banner per step and a legend for states.
- **Why it stayed down.** A second stepper through the recovery dependency and the human fix, in the source's order.
- **Try it**, only when one parameter decided the outcome (a timeout, a limit, a retry count): a live model whose default reproduces the failure. The caption says it is not the real system and lists every invented parameter.

For a decisions incident, add:
- **The safeguards and their state.** A table: each safeguard that existed on paper (backups, replicas, alerts, confirmation prompts), what state it was in when needed, and why. This is usually the central table of the page.
- **The moment of the mistake.** One small figure or stepper of the action that went wrong (which host, which command), drawn without blame.
- **Lessons**, when the reader asked for them or the source states them: a table pairing each failure with what it teaches. Lessons the source does not state are yours: say in a sentence that they are this page's reading, and keep a column that is not from the source (for example "check in your own system") visibly labelled as such.

If the source states no lessons and you add none, say so in one `.aside.note` line. Do not close with takeaways that repeat the recap.

## Honesty rules specific to incidents
- Use the source's words for causes. Do not add a cause the source did not state, even if it seems obvious.
- Counts of nodes, retries, latencies: if absent, any number you draw is illustrative and captioned so.
- Do not name or blame people or teams. Describe systems.
- Derived numbers (e.g. 9:16 PM to 1:30 AM = 4 h 14 min) are fine; show what they span and label them "derived from the timeline".
- Time zone as given. Do not convert.
- Scope and status words ("every", "all", "is changing", "nothing could") need a source sentence. Prefer "the healthy ones" to "every node", "action items" to "changes", "the system could not" to "nothing could".
- When the source calls something circular or a deadlock but does not say why, draw only the sourced dependency and show the unexplained part as "not stated".

## Also use
`reference/claim-ledger.md` for every timestamp, duration and count (derive spans yourself and show them), and `reference/poke-holes.md` for the understanding holes: the skipped step, the missing why, the obvious next question.
