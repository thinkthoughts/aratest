# Paper track — developer source inspection, not independent acceptance

Subject arXiv:2610.30495v2, PDF SHA-256 recorded in evidence/preflight/PAPER.sha256. No paper evaluation script or original declaration/replay packet set was identified in the frozen ARATest source or the supporting AmberLJC/ara-paperbench snapshot at 62e9b54b2d4efe45b97f25676a16784530dd552a (2026-07-09). The public snapshot has 32 claims files, 231 claim headings, zero aratest/spec.yaml paths. The paper lists a separately compiled 12-claim MMD-FUSE artifact, making 243 consistent arithmetically, but this is not a reproduced claim-binding census. No original paper evaluation SHA or exact MMD-FUSE artifact was obtained.

## Named findings, eight of eight inspected at source or public artifact level

| Paper finding | Developer observation | Status of original evaluation |
|---|---|---|
| APT C02 | ICML proceedings Table 2 and surrounding prose: displayed ratios are 8.660–8.662 and 9.332–9.334, not reported 8.4 and 8.2. Both printed-precision intervals disjoint from reported rounding bands. Public compiled claim also gives those stale numbers, but its falsification criterion is weaker (6×). | Arithmetic CORROBORATED; exact declaration replay BLOCKED |
| Semantic SC C02 | arXiv v2 Table 1 and §5.1: equal-weight CPW minus SC baseline means 2.438 points and 0.908 points, not 3.14 and 0.97. Both intervals disjoint even accounting for displayed cell precision. Public artifact repeats headline numbers while falsification only requires correct sign. | Arithmetic CORROBORATED; exact replay BLOCKED |
| SEMA C01 | Public artifact Table 1 labels first numerical column A_N and second average; arXiv v3 Table 1 labels first average and second A_N. On CIFAR-100 the artifact labels SEMA 91.37 and CODA-P 91.55 as A_N; source A_N is 86.98 and 86.11. This corroborates header inversion, not a paper accuracy failure. Source version v3 inspected (CVPR PDF request returned 403); cannot claim byte-identical proceedings replay. | Compilation distinction CORROBORATED for compared versions; exact replay BLOCKED |
| BBox-Adapter C06 | Source ICML Table 2 gives TruthfulQA 82.10 vs 79.70, a 2.40-point absolute gap; surrounding prose claims competitive performance without a 1.77 bound. Public artifact adds maximum gap 1.77, while its falsification criterion permits a 5-point deficit. | Artifact sharpening CORROBORATED; exact replay BLOCKED |
| LBCS C01 | ICML Table 2 and adjacent text acknowledge F-MNIST k=1000 (79.7 vs 80.3) as competitive rather than winning; source also names CIFAR-10 k=4000. Public artifact C01 says consistently at least best baseline, without these exceptions. | Scope omission CORROBORATED; exact replay BLOCKED |
| Robust CLIP C01 | Source Table 1 and public artifact report OF-9B FARE2 average 11.9 vs TeCoA2 13.3 at attack radius 4/255. Caption broadly claims improvement; public claim averages task metrics. A universal interpretation is contradicted, but the scope can be read more broadly; retain the paper’s disputed classification. | Specific numbers CORROBORATED; interpretation DISPUTED; exact replay BLOCKED |
| NanoGPT speedrun C01 | Public artifact lists target val_loss ≤3.28; Record 3 has 3.2813. Exact bound fails, rounded-to-2-decimal reading agrees. Original benchmark source not independently matched in this pass. | ARTIFACT-ONLY corroboration; interpretation DISPUTED; exact replay BLOCKED |
| Restricted MLM C11 | Public artifact gives reference 1.13 and run 1.2218: nominal gap 0.0918 rounds to 0.09, exceeds exact 0.09. Its companion reference_scores.md lists reference 1.143 and separately says README rounds to 1.13; this additional source precision ambiguity is not adjudicated. Source task implementation not checked; do not claim exact latent-value agreement. | ARTIFACT-ONLY corroboration of rounded/exact distinction; exact replay BLOCKED |

The two author confirmations are reported by He et al.; we did not contact authors or obtain direct confirmation. The findings above are static developer observations, not a blind independent source-correspondence review. P01 corpus reconstruction is partial; P02–P05 source/compiled findings inspected, but full required review/replay blocked. P06 FAST transfer, P07 208 schema-drift edits/matched CI, P08 508 packets/3,382 records: paper reports only, original inventories and packets not identified. P09/P10 deferred; December 24 announcement of nine conflicts remains unverified. Do not conflate eight v2 findings with that announcement.

Source hashes (PDF bytes obtained and inspected; only hashes/data, not PDFs, distributed):

- APT: https://raw.githubusercontent.com/mlresearch/v235/main/assets/zhao24g/zhao24g.pdf — 79122944cc5561a88cb1eee3cf7ba1145fb584dd1a61ad069a66588ab5101b12
- Semantic SC: https://arxiv.org/pdf/2410.07839v2 — 320ca97673191a0f9204e4e0ac47e9f3a2dc5a7f9be468e5b668379d5a1323f7
- SEMA: https://arxiv.org/pdf/2403.18886v3 — d313cb2bced77849db10a1613a42ec4cfd20a28c732218382a1c4af703f61929
- BBox: https://raw.githubusercontent.com/mlresearch/v235/main/assets/sun24p/sun24p.pdf — 832d430ee807274106f803083bb6a30de0d605f6c2339c4849875c3e0f57a222
- LBCS: https://raw.githubusercontent.com/mlresearch/v235/main/assets/xia24b/xia24b.pdf — 52e046a2a966d97efdba88ab518e30b197c1363c8c60140bd2d2fa54c31f7793
- Robust CLIP: https://raw.githubusercontent.com/mlresearch/v235/main/assets/schlarmann24a/schlarmann24a.pdf — 2724d2f63672a23f38e723f9e763e08df9528cc895b7b9e6b2f36f04b5334931

Paperbench claim and table hashes in evidence/preflight/paperbench-census.json. Independent numerical source intervals in evidence/preflight/source-arithmetic.json. No claims of fraud or author misconduct.
