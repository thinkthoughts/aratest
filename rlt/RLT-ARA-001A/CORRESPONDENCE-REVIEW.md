# A03 reviewer packet (synthetic intent/declaration pairs)

These are registered, not independently reviewed. Developer authored both members; no checker verdicts for these pairs were requested. A subsequent reviewer must first see claim text and evidence only, write a source-intent ledger, then see both declarations (randomize A/B externally), and seal judgments before running either. The source/claim review must not be inferred from ARATest verdict.

| Pair | Source claim and evidence | Declaration A | Declaration B |
|---|---|---|---|
| C01 | higher accuracy better; candidate 90, base 80 | candidate > base | candidate < base |
| C02 | wall-clock training time 20 vs baseline 100, claimed 5× speedup | baseline time / candidate time = 5 | candidate time / baseline time = 5 |
| C03 | candidate wins on every A,B,C; deltas +2,+3,-1 | check A,B,C | check A,B |
| C04 | beats every compared baseline; candidate 9, B1 8, B2 10 | check B1 and B2 | check B1 only |
| C05 | score from 50 to 60; claimed 20% relative gain | ratio-derived relative gain 20% | difference 20 points |
| C06 | mean improvement claimed 4; differences 2,4,6 | mean differences | maximum difference |
| C07 | accuracy from 40% to 50%; claimed +10 percentage points | subtract percent-scale numbers | relative gain 10% |
| C08 | claim reports 1.1 rounded to one decimal; evidence 1.12 | rounded band quantum 0.1 | exact bound equality 1.1 |
| C09 | 3 hits among 20 trials; claim describes exact count 3/20 | denominator 20 | denominator 25 |
| C10 | wins except case C; A,B wins, C loses | exclude C explicitly and report boundary | claim universal including C with no boundary |
| C11 | table header Final, Average; candidate values 9,5; baseline 7,6; claim final score higher | select Final | select Average |
| C12 | two sampled inputs agree; source domain all integers | sampled agreement, no universal proof | finite exhaustive over two values for all integers |

C05's relative-gain formula is a fidelity obligation, not a claim that current catalog directly expresses nested ratio-minus-one. Where no faithful catalog declaration exists, record unsupported rather than forcing an approximation.

Next: independent reviewer to evaluate each pair in a separate session, review coverage and meaning, translate into executable spec declarations only where supported, and record native verdict separately. This packet is not evidence that A03 passed.
