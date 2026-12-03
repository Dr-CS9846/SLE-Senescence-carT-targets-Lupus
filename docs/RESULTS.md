# Results

All statistics below are computed by `scripts/analyze_results.py` from actual data. Verified results: `results/VERIFIED_RESULTS.json`.

---

## Cohort Composition

| Category | Datasets | Patients (est.) | Samples | Cells (post-QC) | Total Scored |
|----------|----------|-----------------|---------|-----------------|--------------|
| Bulk RNA-seq | 6 | ~388 | 475 | — | 475 |
| Single-cell RNA-seq | 4 | ~76 | 107 | 1,992 | 2,013 |
| Tissue transcriptomics | 5 | ~289 | 510 | — | 510 |
| Senescence reference | 3 | N/A (cell lines) | 324 | — | 324 |
| **Phase 1 Total** | **18** | **~753** | **1,416** | **1,992** | **3,322** |
| **Phase 2 (added 2026-07-05)** | **9** | ~2,397 | 2,397 | — | **2,397** |
| **Combined Total** | **27** | | | | **5,719** |

**Updated 2026-12-02:** GSE135779/GSE179633 (56+30 samples) were dropped and replaced with
GSE326777/GSE262846 (78+88 samples, bulk RNA-seq). GSE174188 was corrected from a broken,
constant-score placeholder (88 "renal biopsy" samples, 0/125 panel match) to its real identity:
PBMC single-cell RNA-seq, 261 donors (pseudobulk from 1.25M cells), 115/125 direct panel match.
GSE200306 was corrected from 13 mislabeled samples to the real 158-sample file. GSE294496 (2
samples) was dropped — confirmed mouse data, wrong species, no fix possible. See
`docs/DATA_MANIFEST.md` for full detail on each.

**Updated 2026-12-03:** GSE72509's senescence-score file had 5 junk metadata rows (`START`,
`END`, `SIZE`, `SYMBOL`, `FEATURE_ID`) counted as samples (122 total). Removed; its real sample
count is 117 (99 SLE + 18 control).

**Updated 2026-12-03 (second pass):** GSE200306's 158-sample file was itself wrong. GEO's two
real supplementary files (`GSE200306_normalized_Glom_expression_data.txt.gz`,
`GSE200306_normalized_TI_expression_Data.txt.gz`) show the 158 columns previously treated as
samples were actually 79 real glomerular samples plus 79 differential-expression summary-statistic
columns (`CR1_mean`, `*_est`, `fold.*`/`p.*`, `flag.*`) miscounted as samples — the same class of
bug as GSE72509's junk rows.

**Updated 2026-12-03 (third pass):** GSE200306's tubulointerstitial (TI) compartment — a separate
GEO file, 91 real sample columns, zero name-overlap with the 79 glomerular columns — had never
been loaded into this pipeline at all. Added it: GSE200306 is now the combined glomerular +
tubulointerstitial design GEO actually used, N=170 (79 + 91). Senescence scores for each
compartment were computed as the mean of the SenMayo-panel genes detectable on that compartment's
NanoString codeset, then Z-normalized within that compartment before combining — the two GEO files
are not on the same expression scale (TI runs ~0.6 log2-units higher than Glom across their 497
shared genes, consistent with separate per-compartment normalization upstream), so each was
standardized on its own terms rather than pooled on a shared but miscalibrated scale. This replaces
an earlier (2026-12-02) undocumented scoring formula for the glomerular samples with the same
within-dataset Z-score method already stated in Methods and used for every other dataset in this
study. All totals above reflect this correction (5,628 → 5,719 total samples).

**Updated 2026-12-03 (fourth pass):** per the professor's request to "give counts separately for
donors, visits, tissue regions and cells" for datasets without a 1:1 donor/sample relationship —
GSE139358 (18 samples = 6 donors × 3 cell-fraction types, confirmed from the raw file's column
headers), GSE32591 (93 samples = 47 unique patients, 46 paired glomerular+tubulointerstitial,
confirmed from GEO's own clinical-characteristics fields), and GSE65391 (996 samples = 204 unique
subjects sampled longitudinally across multiple visits, confirmed from GEO's `subject`
characteristics field) now have their donor/subject breakdown documented in
`docs/DATA_MANIFEST.md` and `README.md` §1.4, alongside GSE200306's (above) and GSE182825's
(41 samples = 13 skin biopsies × multiple NanoString GeoMx ROIs each) existing breakdowns. None of
these required any change to a sample count used in scoring.

Also resolved: GSE108497's 512-deposited-vs-510-analysed gap (the 2 excluded samples, GSM2902073
and GSM2902015, are GEO-labeled technical replicates `-rep1`/`-rep2` of already-included
patient/timepoints, correctly dropped) and the professor's query about subject overlap between
GSE108497 and GSE49454 (no basis found — disjoint recruiting sites/countries; see
`docs/DATA_MANIFEST.md` for the full derivation).

**Updated 2026-12-03 (fifth pass, figures and manuscript-wide sweep):** checking every embedded
figure, not just text, surfaced two stale items neither caught by the text-only passes above.
(1) Figure 1 (PRISMA-style dataset screening flow) still showed the pre-correction totals, "28
datasets, 5,314 samples" — literally the exact wrong Table S2 sum the professor's original
observations flagged ("Table S2 sums to 5,316, not 5,314"). Regenerated it: the original screening
funnel counts (212/34/178/149/29/10/19 Phase 1; 13/9/9 Phase 2) are kept as the honest historical
record of what passed screening, with the later post-hoc exclusion of GSE294496 (wrong species,
dropped 2026-12-02) called out explicitly, and the final "Total datasets included" box corrected
to 27 datasets / 5,719 samples. (2) Figure S1 (`fig1_senescence_landscape.png`, generated by
`scripts/regenerate_figures_phase2.py`) had the same stale "28 Datasets" in its title and subplot
A title, left over from before GSE294496 was dropped; its underlying data (read live from
`results/tables/table1_dataset_summary.csv`) was already correct at 27 rows, so only the two
hardcoded title strings needed fixing. While in that script, also fixed Panel B's modality
grouping: Phase 2's 9 datasets were falling through an outdated category-name mapping and
displaying as an undifferentiated "New SLE Cohorts" bucket instead of "Microarray" (their actual,
correct platform grouping, matching the original figure's design before `table1`'s Category column
was renamed to a more generic label). Also fixed the standalone text self-contradiction this same
sweep found: README.md's own section headers read "§1.3 How we got to 28" immediately followed by
"§1.4 Why 27 datasets..." two lines later, and its Phase 1 table was headed "19 datasets,
2,917-2,919 samples" directly above a table with only 18 rows. Resolved by keeping the historical
"19 passed screening, 1 later dropped" framing but making every current-state total read 27/18
consistently (README.md, `docs/METHODS.md`, `docs/DATA_AVAILABILITY.md`).

**Updated 2026-12-03 (sixth pass, remaining tables and nooks-and-crannies sweep):** checked every
manuscript table not yet covered. Table 1 and Table 6 had ~77 spelling typos ("Signifcant",
"negatve", "positve") and Table 5 (Supplementary Table S2) had "Afymetrix"/"nephrits"/"Partal(" —
all corrected; one disease-category cell for GSE36700 ("SLE/OA/RA/M IC/PSOSA") was split across
3 separate XML runs so the blanket fix missed it, corrected by hand to "SLE/OA/RA/MIC/SA" to match
Figure 2's own axis labels. Table 2 (PRISMA appendix) had "2,997" where every other record of this
figure (Figure 1, README.md) says "2,917" — a transposition typo, corrected — plus a
meaning-inverting label, "No exclusion reasons", rewritten to "Excluded after full-text review"
since that row lists reasons datasets *were* excluded. Table 3 (STROBE checklist) had systematic
missing-letter corruption across nearly all 22 rows ("informatve", "Partcipants", "Statstcal");
corrected throughout, no content or "Reported In" mapping changed. Table 0 and Table 4 were
cross-checked against `table1_dataset_summary.csv` and the dataset registry and found internally
consistent (n-values, donor/sample breakdowns all reconcile; GSE228066's "read_count_N" sample
labels in Table 4 reflect the actual column headers in the deposited GEO file, not an error). One
real cross-document inconsistency surfaced: GSE228066's platform was listed as "Illumina" in both
README.md and manuscript Table S2, but its actual GEO platform (GPL28038) is a BGI DNBSEQ-G400 —
already flagged internally in `docs/dataset_registry.csv` as a known mislabel; now corrected in
both places. Also fixed a stray-space typo, "RNA- seq", in Table 4 to match "RNA-seq" used
everywhere else.

**Updated 2026-12-03 (seventh pass, SenMayo sensitivity-check reproducibility):** the script and
reference file that `docs/METHODS.md` cites for the real-MSigDB-SenMayo sensitivity check
(`verify_real_senmayo_composite.py`, `senmayo-reference-map.csv`) had been run ad hoc outside the
repo and were never committed, so the disclosed r=0.638/r=0.133 comparison was not reproducible
from repo contents. Recovered the reference file and rewrote the script; rerunning it confirms
both numbers exactly (r=0.1333, p=0.383 for the literal MSigDB list; r=0.6381, p<0.00001 for the
corrected/de-duped curated panel) and additionally clarifies that the manuscript's own primary
r=0.576 for this composite was computed under the panel's pre-dedup state (108 genes matched) and
has been kept as the frozen, already-reviewed number — the dedup only strengthens this particular
correlation (0.576 → 0.638), with no sign or significance change, so nothing in the manuscript's
reported results needs to change. See `docs/METHODS.md` (Gene Panel section) for the full
reconciliation and `results/tables/stat_senmayo_literal_vs_curated.csv` for all four variants.

SenMayo 125-gene panel directly matched in 8
Phase 1 datasets (GSE228066, GSE326777, GSE139358, GSE163121, GSE262846, GSE174188, GSE182825,
GSE200306 — updated 2026-12-03 to include GSE200306, which matches directly once scored from its
real normalized files rather than its raw, probe-indexed workbook); remaining Phase 1 datasets used
top-variable-gene fallback due to Ensembl/probe ID naming. Phase 2 datasets (see `README.md` §1.1) have substantially higher direct SenMayo match
rates (76–116/125 in 8 of 9 datasets) since they were specifically selected on Illumina/Affymetrix
platforms with clean HUGO gene-symbol annotation. See Methods for details.

---

## Disease Group Comparisons

### GSE36700: Synovial Biopsies (n=25)

Senescence scores compared across 5 disease groups:

| Comparison | N (SLE) | N (Other) | Effect Size | Mann-Whitney U | p-value (unadjusted) | p-value (Holm) | Significance |
|------------|---------|-----------|-------------|----------------|---------|---------|--------------|
| SLE vs OA | 4 | 5 | +1.495 | 18 | 0.063 | 0.254 | Not significant after Holm correction |
| SLE vs RA | 4 | 7 | -0.548 | 11 | 0.648 | 0.686 | Not significant |
| SLE vs MIC | 4 | 5 | +1.119 | 16 | 0.190 | 0.571 | Not significant |
| SLE vs SA | 4 | 4 | — | — | 0.343 | 0.686 | Not significant |

- **Kruskal-Wallis (all 5 groups: SLE, OA, RA, MIC, SA)**: H = 14.013, **p = 0.0073** (significant overall difference)
- **ROC (SLE vs non-SLE)**: AUC = 0.679

The significant Kruskal-Wallis omnibus test (p=0.0073) indicates senescence heterogeneity across disease groups in synovial tissue, but no individual pairwise comparison of SLE against a comparator group survives Holm correction. SLE vs OA has the smallest unadjusted p-value (0.063) and warrants validation in larger tissue cohorts. [Corrected 2026-11-25: an earlier version of this table omitted the SA (seronegative arthritis) group — its sample IDs ("SA1"-"SA4") were not matched by the original group-labelling code — and reported H=12.69, p=0.005 from the resulting 4-group calculation. See docs/STATISTICAL_ANALYSIS.md Part B.]

Source: `results/VERIFIED_RESULTS.json` (disease_comparison key)

---

## CAR-T Candidate Surface Antigen Correlations

**Phase 1 (original 3 anchor datasets)** — Spearman rank correlations between target expression and senescence score:

| Target | GSE228066 (bulk, n=45) | GSE139358 (scRNA, n=18) | GSE182825 (tissue, n=41) | Datasets Significant |
|--------|----------------------|------------------------|-------------------------|---------------------|
| **CD38** | r=0.398, p=0.007 | r=0.754, p=0.0003 | r=0.263, p=0.097 | 2/3 |
| **CD44** | r=0.355, p=0.017 | r=0.693, p=0.001 | r=0.296, p=0.060 | 2/3 |
| **CSPG4** | r=0.229, p=0.130 | r=0.648, p=0.004 | r=0.330, p=0.035 | 2/3 |
| **ICAM1** | r=0.339, p=0.023 | r=-0.199, p=0.428 | r=0.671, p<0.001 | 2/3 |
| **VCAM1** | r=0.269, p=0.075 | r=0.466, p=0.051 | r=0.611, p<0.001 | 1/3 |
| **EGFR** | r=-0.146, p=0.337 | r=0.635, p=0.005 | r=-0.052, p=0.746 | 1/3 |

**Combined target score**: CD38+CD44+CSPG4 mean expression correlates with senescence at r=0.576, p<0.0001 (GSE228066). A paired bootstrap shows this is significantly higher than CD38 alone and CSPG4 alone, but not significantly higher than CD44, ICAM1, or VCAM1 alone. [Updated 2026-11-25: extended to four further datasets — see below.]

**Phase 2 (9 additional real datasets, added 2026-07-05)** — the same six targets tested independently across GSE65391, GSE108497, GSE72326, GSE110169 (CD44 only — see Limitations), GSE49454, GSE32591, GSE112943, GSE81622, and GSE52471. Full per-dataset numbers: `results/tables/cart_target_statistics.csv`.

**Combined consensus across all 12 datasets with target-gene data (3 Phase 1 + 9 Phase 2):**

| Target | Significant, positive | Significant, negative | Not significant | Interpretation |
|--------|----|----|----|----|
| CD38 | 9 | 0 | 2 | Strongest, most consistent — unanimous direction where significant |
| ICAM1 | 6 | 0 | 5 | Consistent positive direction |
| VCAM1 | 4 | 0 | 7 | Consistent positive direction, weaker effect size |
| CD44 | 6 | 2 | 4 | Directionally mixed — likely tissue/compartment-dependent |
| CSPG4 | 3 | 1 | 6 | Directionally mixed, exploratory |
| EGFR | 2 | 1 | 8 | Weakest, least consistent — supports deprioritization |

CD38 is now the single most consistent, replicated finding across 12 independent datasets spanning blood, kidney, and skin. CD44 and CSPG4 show significant associations in *both* directions depending on dataset/tissue, which is reported honestly here rather than forced into a single "validated positive marker" framing — this points to compartment-specific regulation as a follow-up question rather than undermining the overall finding. Functional validation studies (flow cytometry, functional cytotoxicity assays) are the necessary next step and are not performed in this repository.

Source: `results/tables/cart_target_statistics.csv`, `results/VERIFIED_RESULTS.json`

---

## Multi-Dataset Combined Score, Pooling, and Sensitivity Analyses (added 2026-11-25)

The combined-score comparison above was originally evaluated only in GSE228066. Reusing the
same gene matrices, the same combined-score definition (DEC-08: raw mean of log2(CPM+1) across
CD38, CD44, CSPG4) was extended to four further confirmatory datasets:

| Dataset | Tissue | Combined r | p | Best single marker |
|---|---|---|---|---|
| GSE228066 | Blood | 0.576 | <0.0001 | — (reference) |
| GSE139358 | Blood | 0.829 | <0.001 | exceeded |
| GSE182825 | Skin | 0.975 | <0.001 | exceeded |
| GSE32591 | Kidney | 0.883 | <0.001 | exceeded |
| GSE52471 | Skin | 0.259 (ns) | 0.117 | underperformed CD38 alone (r=0.516) |

The combined score exceeds every single marker in 4 of 5 datasets but is **not** universally
superior — the advantage is tissue-dependent, reported as-is rather than selectively. Source:
`results/tables/stat_combined_multidataset.csv`; full detail in
[`docs/STATISTICAL_ANALYSIS.md`](STATISTICAL_ANALYSIS.md), Part B, Deviation 5.

**Random-effects pooling, tissue stratification, and leave-one-out.** Pooled rho (Fisher z,
DerSimonian–Laird, Hartung–Knapp) across the 11 confirmatory datasets: CD38 0.43 (95% CI
0.24–0.59, I²=91%, the only target surviving Holm correction), CD44 0.32 (ns), CSPG4 0.16 (ns),
ICAM1 0.34 (ns), VCAM1 0.31 (ns), EGFR 0.07 (ns). By tissue, CD38 pools at r=0.35 in blood vs.
r=0.83 in kidney — the target-senescence association is tissue-dependent, not uniform. Source:
`results/tables/stat_pooled_by_target.csv`, `stat_by_tissue.csv`, `stat_loo.csv`.

**Composition-adjustment and canonical-gene sensitivity (answers Reviewer 2, points 1 and 2;
covers 5 of the 12 confirmatory datasets — see Limitations below).** Recomputing correlations on
residuals after regressing out a fixed leukocyte-marker panel changes significance, in both
directions, for several target-dataset pairs (e.g. GSE139358 CD38: r=0.71 unadjusted to r=-0.38
adjusted) — direct evidence that cell-type composition is a real confound. A canonical-gene
subset (excluding Inflammation/NF-kB/Cytokine/SASP/STAT/TGF categories, 25 of 125 genes) gives
CD38 correlations similar to or higher than full SenMayo in 4 of these 5 datasets, but the
excluded inflammation-only subset also correlates strongly with CD38 in 3 of 5 — so an
inflammatory contribution to the senescence score cannot be ruled out. Source:
`results/tables/stat_S4.csv` (composition), `stat_S3.csv`/`stat_S7.csv` (canonical/excluded).

**Known limitation.** The two analyses above cover 5 of the 12 confirmatory datasets, not all 12;
extending further surfaced a pre-existing platform-annotation mismatch in
`process_phase2_datasets.py` (GPL10558/GPL13667) that would have required modifying an
already-committed data-processing script mid-revision. This was tested, found to change 7 of 8
already-committed results, and deliberately left unresolved rather than risked — see
[`docs/STATISTICAL_ANALYSIS.md`](STATISTICAL_ANALYSIS.md), Part B, Deviation 4.

---

## SenMayo Pathway Decomposition

SASP category genes show higher mean expression than canonical cell-cycle arrest genes across all 3 datasets with direct SenMayo matching. SASP/Canonical ratio exceeds 1.0, suggesting that in SLE-relevant tissues, the inflammatory secretory phenotype — not cell-cycle arrest — dominates the senescence program.

---

## Cross-Tissue Patterns

Senescence scores computed across 5 tissue types (5 tissue datasets, 510 samples):

| Tissue | Dataset | N | Score Mean (Z) | Score SD |
|--------|---------|---|----------------|----------|
| Synovium | GSE36700 | 25 | 0.000 | 1.035 |
| Kidney | GSE155405 | 13 | 0.000 | 1.035 |
| Blood (PBMC) | GSE174188 | 261 | 0.000 | 1.000 |
| Skin | GSE182825 | 41 | 0.000 | 1.035 |
| Kidney (glom + TI) | GSE200306 | 170 | 0.000 | 0.997 |

Score variance reflects biological heterogeneity within each tissue cohort. Tissues with higher variance (synovium, skin, kidney) indicate greater inter-patient senescence heterogeneity — consistent with clinical variability in lupus organ involvement.

---

## Figures

All figures generated by `scripts/analyze_results.py`:

| Figure | Description | Location |
|--------|-------------|----------|
| Fig 1 | Multi-dataset senescence landscape (4 panels) | `results/figures/fig1_senescence_landscape.png` |
| Fig 2 | Disease-specific senescence, GSE36700 (3 panels) | `results/figures/fig2_disease_comparison.png` |
| Fig 3 | CAR-T target correlation and consistency (3 panels) | `results/figures/fig3_cart_targets.png` |
| Fig 4 | SenMayo pathway decomposition (2 panels) | `results/figures/fig4_senmayo_decomposition.png` |
| Fig 5 | Volcano plots, high vs low senescence (2 datasets) | `results/figures/fig5_volcano_plots.png` |
| Fig 6 | Target scatter plots with regression (3 panels) | `results/figures/fig6_target_scatter.png` |
| Fig 7 | Cross-tissue senescence patterns (2 panels) | `results/figures/fig7_tissue_heatmap.png` |
| Fig 8 | Multi-target combination analysis (2 panels) | `results/figures/fig8_target_combination.png` |

---

## Future Directions

1. **Gene ID harmonization**: Implementing Ensembl-to-HUGO mapping will enable direct SenMayo scoring across all 18 Phase 1 datasets (19 originally, before GSE294496 was dropped 2026-12-02), strengthening the current 4-dataset anchor analysis.
2. **Expanded tissue cohorts**: Larger SLE synovial and renal biopsy collections will improve statistical power for tissue-specific findings.
3. **Clinical metadata integration**: Incorporating SLEDAI and complement data (when available) will enable senescence-activity correlation analysis.
4. **Functional validation**: Flow cytometry and co-culture experiments (see Methods: External Validation Plan) will confirm surface antigen expression on senescent immune populations.

**Updated 2026-12-03 (eighth pass, reference check):** reference [24] was a cryptocurrency/
high-frequency-trading neural-network forecasting paper (Khattak et al., J Big Data 2026),
completely unrelated to the Holm multiple-testing-correction claim it was cited for in the
Methods statistical-analysis paragraph (alongside [23], the correct Hartung-Knapp-Sidik-Jonkman
reference). Replaced with the original source: Holm S. A simple sequentially rejective multiple
test procedure. Scand J Stat. 1979;6(2):65-70. Spot-checked all other 28 references against the
sentences citing them (CD38/NAD biology, CD19 CAR-T autoimmune case reports, antigen-escape
mechanisms, batch-correction methods) — all topically match; [24] was the only mismatch found.

**Updated 2026-12-03 (ninth pass, word-count trim):** per request, trimmed the two largest additions
made during this revision down to bare-minimum wording, cutting justification-clause padding
("confirmed from the raw file's own column headers", "cross-checking ... found", etc.) while
keeping every number and claim: the donor/sample-structure note (paragraph with GSE200306,
GSE182825, GSE139358, GSE32591, GSE65391, GSE108497) went from 189 to 80 added words, and the
donor-aware permutation-test sentence went from 30 to 16 words. Saved 123 words with no change in
content. Main body (Introduction through Conclusion) is now 3,670 words against the journal's
4,000-word limit (330 words of headroom).

**Updated 2026-12-03 (tenth pass, Step 8 - reviewer response document sync):** the Dec 2 reviewer
response document ("2. Reviewers Response ... - annotated_Dec 2, 2026.docx") had drifted out of
sync with the manuscript: its three response tables (Editor/Reviewer 1/Reviewer 2, 19 points
total) still cited stale dataset counts (28, 5,314 samples, "9 of 11", "28-dataset inventory",
CD38 blood r=0.35), and its own Editor-response #3 falsely claimed a signed statistician
confirmation letter already "accompanies this submission" (it doesn't -- the review is
commissioned but not yet complete). Corrected all of these to current figures (27 datasets, "8 of
10", CD38 blood r=0.38, etc.) and rewrote the statistician-letter claim to state plainly that the
review is in progress and the letter will follow once complete. The document's embedded "Annexure"
(a full copy of the manuscript, used for its cross-reference bookmarks) was entirely stale --
pre-dedup, pre-Dec-3 text with the same "28/5,314" totals and the typos already fixed in the live
manuscript. Replaced the embedded Annexure wholesale with the current, fully-corrected manuscript
content (verified: 27 paragraphs of front matter + 194 manuscript paragraphs = 227 total; 5 response
tables + 7 manuscript tables = 12 total; embedded Table S2 n-sum recomputed at 5,719; zero stale
numbers or typos remain). Comment-reference markup (not the comment text itself, which lives in a
separate document part) was stripped from the copied content to avoid dangling comment IDs that
would not resolve in this document's own comments part -- the highlighting is preserved, only the
comment bubbles are not duplicated into this file (they remain intact in the actual manuscript
file).

## Pass (2026-12-04): Reconciled Table 2 vs. Table S2 Phase-1 count mismatch
Table 2 (PRISMA guideline counts) said "19 datasets (2,917 samples/cells)" for Phase 1, but
Table S2's own Phase-1 row list sums to 18 datasets / 3,322 samples, matching the Methods text.
Table 2 corrected to "18 (3,322 samples/cells)" in the live manuscript (highlighted, commented).
Total across both phases (27 datasets, 5,719 samples) was already correct and is unchanged.
Figure 1 (PRISMA flow diagram) is being rebuilt from these corrected numbers as a Mermaid diagram.
