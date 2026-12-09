# Writing the prose

Read this before writing any page. `tighten.md` is the pass you run afterwards; this is how to write so that pass has little to do.

## The base
Optimize for understanding, not verbosity. Plain, everyday words, active voice, present tense. One term per concept, defined where it first appears. Numbers over adjectives. If two sentences and a tiny example make an idea click, never write two paragraphs.

**Prose and visuals work together.** Keep paragraphs short: 1 to 3 crisp sentences that move from claim to reason to consequence. Whenever a reader would have to hold a spatial structure, sequence, or trade-off in their head from prose alone, pair the text with a diagram (`.split.wide` keeps the picture beside the explanation) or pull the core intuition into a `.callout` box. Give longer prose runs clear entry points: a takeaway heading, a strong opening sentence, a callout, a pull quote, or a table. Never leave a wall of text with no visual anchor.

**Say it once.** Do not repeat the same point across the dek, recap strip, body paragraph, and figure caption. If a diagram or table already makes a fact obvious, delete the sentence that narrates it.

**Say why it matters** in the dek or the first paragraph: one to three lines on what to do, build or believe differently, naming the audience. Never inflate it, and keep the numbers and caveats in the summary.

**Bullets are for parallel items,** not for reasoning. Do not break a causal argument into fragments.

**Concrete examples, never analogies.** Explain with a tiny, real input and output — never "X is like a notebook / restaurant / post office / cheque stub". Analogies force the reader to learn a fake model, map it onto the real thing, and then unlearn where it breaks. A concrete example teaches the real mechanism directly in fewer words.
- **Bad (analogy):** "A write-ahead log is like writing the cheque stub before cashing the cheque."
- **Good (concrete example):** "Before changing Alice's balance from $100 to $80 in the table, the database appends `Alice -20` to a log file on disk. If power fails mid-update, it replays that line on restart."

## Eight habits
The examples come from different kinds of page on purpose. Take the habit, not the words: every example below is about some other subject than yours.

**1. Concrete example before the rule.** Show one small, concrete case (`input -> step -> output`) first, then state the general rule in one sentence. Never make a reader decode two paragraphs of abstract theory before seeing what it does on one real item.
- "Alice requests `/orders/4417` twice in 50 ms. The first call hits the database and stores the JSON under `order:4417` for 60 s; the second reads straight from memory. That is read-through caching."
- "Hash `"cat"` to bits 2 and 7, and set both to `1`. Later, `"dog"` hashes to bits 2 and 5; bit 5 is `0`, so `"dog"` was never added."

**2. Plain words first, then the term.** Describe what happens in words a person outside the team would use, and give the term after. Then the term is free to use.
- "The gateway remembers an answer for 60 seconds, so it does not ask the database on every call. This is caching."
- "Each replica writes down what it is about to do before it does it, so it can finish the job after a crash. That record is the write-ahead log."

A sentence that needs three terms to parse is the sign to do this.

**3. Short sentences, one fact each.** Where a risk or a rule matters, use a run of them.
- "Older code reads only one column. It does not know the second exists. Everyone gets in, at any hour."
- "The backup job ran every night. It had failed every night for a month. Nobody was on the alert list."

Do not join them with "which", "thereby" or "resulting in".

**4. Headings are full claims with the consequence in them.** The reader should learn the rule and the surprise from the heading alone.
- "A false condition with no else makes the row disappear, not deny"
- "Recovery needed the thing that was down"
- "Two filters at half the size beat one at full size"

A heading for something the reviewer must rule on states the requirement: "A remembered allow must not keep working after access is taken away".

**5. Say what it is not.** A reader's wrong guess is usually predictable, so close it, once per mechanism.
- "Nothing is pushed to the workers; each one asks."
- "A Bloom filter never says no by mistake. It only says yes by mistake."
- "The model does not look words up. It predicts the next one."

**6. Restate anything formal in words.** After a condition, a query, a schema or a formula, add one line beginning "In words:" that says what it does on the running example. After a rule for where things go, add the test a reader can apply.
- "In words: allow when the member's team is support and it is office hours in India."
- "In words: with 10 bits per key, about 1 lookup in 100 says yes for a key that was never added."
- "The test: if a change needs a new row, it is data. If it needs a new operator, it is code, which means a release."

**7. Name people, things and times in examples.** "Alice, on Tuesday at 10:30" is followed more easily than "a user, during the window". "Order 4417, placed at 23:58" beats "an order near midnight". Keep the same names for the whole page; this is the running example in prose.

**8. State what is undecided and unmeasured as plainly as what is decided.** Put it in the body where the reader needs it, not only in the gaps report.
- "None of the three is decided yet."
- "Not measured yet: today's p99, and what the extra call adds to it."
- "The authors do not say why they stopped at six layers."
