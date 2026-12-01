# Ledger: Attention Is All You Need (arXiv 1706.03762 v7)

Source opened: PDF fetched from https://arxiv.org/pdf/1706.03762 (v7, 2 Aug 2023), text via `pdftotext -layout`; pages 3, 4, 13, 14 also read as images for Figures 1 to 4. Metadata from https://arxiv.org/abs/1706.03762.

## Claims

| claim | value | where it comes from | status |
|---|---|---|---|
| arXiv id and version | 1706.03762, v7 | PDF margin, abs page | verified |
| first submitted | 12 Jun 2017 | abs page | verified |
| version read, revised | 2 Aug 2023 | PDF margin, abs page | verified |
| venue | NIPS 2017 (31st conference) | PDF page 1 footer | verified |
| benchmark name | WMT 2014 | abstract, section 5.1 | verified |
| parsing test set | Section 23 of WSJ | Table 4 caption | verified |
| EN-DE BLEU, Transformer (big) | 28.4 | Table 2; abstract; section 6.1 | verified |
| EN-DE BLEU, Transformer (base) | 27.3 | Table 2 | verified |
| EN-DE BLEU, ConvS2S ensemble (best prior) | 26.36 | Table 2 | verified |
| EN-DE BLEU, GNMT + RL ensemble | 26.30 | Table 2 | verified |
| EN-DE BLEU, MoE | 26.03 | Table 2 | verified |
| EN-DE BLEU, ConvS2S | 25.16 | Table 2 | verified |
| EN-DE BLEU, GNMT + RL | 24.6 | Table 2 | verified |
| EN-DE BLEU, ByteNet | 23.75 | Table 2 | verified |
| EN-DE margin over best prior | more than 2.0 BLEU; 2.04 | section 6.1 says "more than 2.0"; derived: 28.4 - 26.36 = 2.04 | derived |
| EN-DE training cost, Transformer (big) | 2.3 × 10^19 FLOPs | Table 2 (estimated, footnote 5) | stated, unverified |
| EN-DE training cost, Transformer (base) | 3.3 × 10^18 FLOPs | Table 2 | stated, unverified |
| EN-DE training cost, ConvS2S ensemble | 7.7 × 10^19 | Table 2 | stated, unverified |
| EN-DE training cost, GNMT + RL ensemble | 1.8 × 10^20 | Table 2 | stated, unverified |
| EN-DE training cost, MoE | 2.0 × 10^19 | Table 2 | stated, unverified |
| EN-DE training cost, ConvS2S | 9.6 × 10^18 | Table 2 | stated, unverified |
| EN-DE training cost, GNMT + RL | 2.3 × 10^19 | Table 2 | stated, unverified |
| EN-FR BLEU, Transformer (big) | 41.8 | Table 2 and abstract | verified |
| EN-FR BLEU, Transformer (big), as written in body text | 41.0 | section 6.1 prose; conflicts with Table 2 and abstract (41.8) | stated, unverified |
| EN-FR BLEU, Transformer (base) | 38.1 | Table 2 | verified |
| EN-FR BLEU, best prior single model (MoE) | 40.56 | Table 2 | verified |
| EN-FR BLEU, ConvS2S ensemble | 41.29 | Table 2 | verified |
| EN-FR BLEU, GNMT + RL ensemble | 41.16 | Table 2 | verified |
| ablation: 8 layers | 25.5 | Table 3 rows C | verified |
| ablation: 1 head uses keys 512 wide; 32 heads use keys 16 wide | 512, 16 | Table 3 rows A | verified |
| EN-FR BLEU, lowest listed baseline (Deep-Att + PosUnk) | 39.2 | Table 2 | verified |
| EN-FR cost claim | less than 1/4 of previous state of the art | section 6.1 | stated, unverified |
| training hardware | 8 NVIDIA P100 GPUs, one machine | section 5.2 | verified |
| base model training | 100,000 steps, 12 hours, about 0.4 seconds per step | section 5.2 | verified |
| big model training | 300,000 steps, 3.5 days, 1.0 seconds per step | section 5.2 | verified |
| EN-DE training data | about 4.5 million sentence pairs | section 5.1 | verified |
| EN-FR training data | 36M sentences | section 5.1 | verified |
| layers in encoder and decoder | 6 each | section 3.1 | verified |
| vector width d_model, base | 512 | section 3.1 | verified |
| feed-forward inner width, base | 2048 | section 3.3 | verified |
| attention heads, base | 8, each 64 wide (512 / 8 = 64) | section 3.2.2 | verified |
| parameters, base and big | 65 million and 213 million | Table 3 | verified |
| big model settings | d_model 1024, 16 heads | Table 3 | verified |
| ablation: base on dev set | 25.8 BLEU | Table 3, newstest2013 | verified |
| ablation: 1 head | 24.9 (0.9 worse) | Table 3 rows A; section 6.2 | verified |
| ablation: 4 heads | 25.5 | Table 3 rows A | verified |
| ablation: 16 heads | 25.8 | Table 3 rows A | verified |
| ablation: 32 heads | 25.4 | Table 3 rows A | verified |
| ablation: key width 16 instead of 64 | 25.1 | Table 3 rows B | verified |
| ablation: 2 layers | 23.7 | Table 3 rows C | verified |
| ablation: no dropout | 24.6 | Table 3 rows D | verified |
| ablation: dropout 0.2 scores 25.5, label smoothing off scores 25.3, perplexity column | 25.5, 25.3 | Table 3 rows D; left off the page for length | dropped |
| ablation: learned positions | 25.7 | Table 3 row E | verified |
| ablation: big model on dev set | 26.4 | Table 3 | verified |
| parsing F1, Transformer, WSJ only | 91.3 | Table 4 | verified |
| parsing F1, Transformer, semi-supervised | 92.7 | Table 4 | verified |
| parsing F1, Dyer et al. 2016 discriminative | 91.7 | Table 4 | verified |
| parsing F1, Luong et al. 2015 multi-task | 93.0 | Table 4 | verified |
| parsing F1, Dyer et al. 2016 generative | 93.3 | Table 4 | verified |
| parsing training data | 40K sentences; about 17M semi-supervised | section 6.3 | verified |
| parsing model | 4 layers, d_model 1024 | section 6.3 | verified |
| attention examples | layer 5 of 6, heads 5 and 6 | Figures 3 and 4 captions | verified |
| page section references | sections 3.2.2, 3.5, 5.2, 6.1, 6.2, 6.3 | the paper's own numbering | verified |
| cost ratio big Transformer vs ConvS2S ensemble | 3.3x | derived: 7.7e19 / 2.3e19 = 3.35 | dropped |
| "state of the art for years", later model names, GPT | none | not in the paper | dropped |
| inference latency or throughput | none | not reported in the paper | dropped |
| positional encoding constant | 10000 | section 3.5 formula; formula not shown on the page | dropped |
| vocabulary sizes | 37000 and 32000 tokens | section 5.1; not needed by this reader | dropped |
| optimizer settings, warmup | 4000 steps, 0.9, 0.98 | section 5.3; not needed by this reader | dropped |
| ablation: the largest head count tried | 32 heads | Table 3 rows A | verified |

## Terms a newcomer will not know
token, vector, embedding, model, parameter, training, inference, GPU, layer, recurrent network (RNN), convolution, encoder, decoder, attention, self-attention, softmax, dot product, BLEU, ensemble, FLOPs, dropout, constituency parsing, F1, dev set vs test set, autoregressive.

## Sequence (what causes what)
1. Recurrent models compute position t from position t-1, so work inside one sentence cannot run in parallel (section 1).
2. Convolutional models run in parallel but need more layers to connect distant positions (section 2).
3. The paper removes both and connects every pair of positions directly with attention (sections 1, 3).
4. Attention: query against keys by dot product, scale, softmax to weights, weighted sum of values (section 3.2.1).
5. Eight heads do this in parallel on smaller projections, then outputs are joined (section 3.2.2).
6. No recurrence means no order, so a position signal is added to the input (section 3.5).
7. Decoder is masked so position i sees only earlier outputs; it still generates one token at a time (section 3.1).
8. Result: better BLEU than prior models on two translation tasks at lower estimated training cost (Table 2).

## Decisions and the reasons the authors give
- Dot-product over additive attention: "much faster and more space-efficient in practice" with optimised matrix code (3.2.1).
- Scale by sqrt(d_k): they "suspect" large dot products push softmax into small-gradient regions (3.2.1). A suspicion, not shown.
- Multi-head: a single head averages; ablation shows 0.9 BLEU worse with one head (3.2.2, Table 3).
- Sinusoidal positions over learned: nearly identical results; chosen because it "may" extrapolate to longer sequences. Not tested (3.5).
- Self-attention over recurrence and convolution: Table 1 (complexity, sequential operations, path length).

## Assumptions I am making that the source does not state
- The 'its' to 'Law' example sentence in the stepper is the paper's Figure 4; the bar heights in my stepper are illustrative, not read from the figure.
- The key-value lookup analogy for a backend reader is mine; the paper only supplies the words query, key and value.
- Definitions of token, vector, GPU, BLEU, softmax, training and inference are general background.

## Unknowns the reader will ask about
- Inference speed, latency, memory: not reported.
- Variance across training runs, statistical significance: not reported.
- Human evaluation of translation quality: not reported; BLEU only.
- Behaviour on long inputs: restricted attention is proposed as future work, not tested.
- Why the body text says 41.0 for English to French while the abstract and Table 2 say 41.8: not explained.
- Measured (not estimated) training cost of the baselines: not available; FLOPs are estimates.
