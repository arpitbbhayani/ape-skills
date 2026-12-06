# Writing the prose

Read this before writing any page. `tighten.md` is the pass you run afterwards; this is how to write so that pass has little to do.

## The base
Plain words, active voice, present tense. One term per concept, defined where it first appears. Numbers over adjectives.

**Prose and visuals work together.** Where the content is reasoning or nuance, write crisp paragraphs of 2 to 4 sentences that move from claim to reason to consequence. Whenever a reader would have to hold a spatial structure, sequence, or trade-off in their head from prose alone, pair the text with a diagram (`.split.wide` works great for keeping the picture beside the explanation) or pull the core intuition into a `.callout` box. Give longer prose runs clear entry points: a takeaway heading, a strong opening sentence, a callout, a pull quote, or a table. Never leave a wall of text with no visual anchor.

**Say why it matters** in the dek or the first paragraph: one to three lines on what to do, build or believe differently, naming the audience. Never inflate it, and keep the numbers and caveats in the summary.

**Bullets are for parallel items,** not for reasoning. Do not break a causal argument into fragments.

**Analogies map mechanisms, not vocabulary,** and only when the literal explanation has failed. "A cache is like a notebook" is vocabulary; "a write-ahead log is like writing the cheque stub before cashing" maps a mechanism. Say where the analogy breaks, in one sentence.

## Seven habits
The examples come from different kinds of page on purpose. Take the habit, not the words: every example below is about some other subject than yours.

**1. Plain words first, then the term.** Describe what happens in words a person outside the team would use, and give the term after. Then the term is free to use.
- "The gateway may remember an answer for a while, so it does not have to ask on every call. This is caching."
- "Each replica writes down what it is about to do before it does it, so it can finish the job after a crash. That record is the write-ahead log."

A sentence that needs three terms to parse is the sign to do this.

**2. Short sentences, one fact each.** Where a risk or a rule matters, use a run of them.
- "Older code reads only one column. It does not know the second exists. Everyone gets in, at any hour."
- "The backup job ran every night. It had failed every night for a month. Nobody was on the alert list."

Do not join them with "which", "thereby" or "resulting in".

**3. Headings are full claims with the consequence in them.** The reader should learn the rule and the surprise from the heading alone.
- "A false condition with no else makes the row disappear, not deny"
- "Recovery needed the thing that was down"
- "Two filters at half the size beat one at full size"

A heading for something the reviewer must rule on states the requirement: "A remembered allow must not keep working after access is taken away".

**4. Say what it is not.** A reader's wrong guess is usually predictable, so close it, once per mechanism.
- "Nothing is pushed to the workers; each one asks."
- "A Bloom filter never says no by mistake. It only says yes by mistake."
- "The model does not look words up. It predicts the next one."

**5. Restate anything formal in words.** After a condition, a query, a schema or a formula, add one line beginning "In words:" that says what it does on the running example. After a rule for where things go, add the test a reader can apply.
- "In words: allow when the member's team is support and it is office hours in India."
- "In words: with 10 bits per key, about 1 lookup in 100 says yes for a key that was never added."
- "The test: if a change needs a new row, it is data. If it needs a new operator, it is code, which means a release."

**6. Name people, things and times in examples.** "Alice, on Tuesday at 10:30" is followed more easily than "a user, during the window". "Order 4417, placed at 23:58" beats "an order near midnight". Keep the same names for the whole page; this is the running example in prose.

**7. State what is undecided and unmeasured as plainly as what is decided.** Put it in the body where the reader needs it, not only in the gaps report.
- "None of the three is decided yet."
- "Not measured yet: today's p99, and what the extra call adds to it."
- "The authors do not say why they stopped at six layers."
