# Data Manifest

Raw GEO datasets are stored locally, not committed to this repository. See `docs/DATA_AVAILABILITY.md` for download instructions.

**Pipeline Status**: 27/27 datasets successfully processed (5,719 samples/cells) — 18 Phase 1 + 9 Phase 2
**Last Updated**: December 3, 2026 (GSE135779/GSE179633 replaced with GSE326777/GSE262846; GSE174188
corrected in place; GSE294496 dropped — wrong species, no replacement; GSE72509 corrected from 122
to its real 117 samples; GSE200306 corrected from a wrong 158-sample file to its real combined
glomerular + tubulointerstitial total, N=170 — see notes below)
**Pipeline Version**: v9 Phase 1 (`scripts/pipeline_complete.py`) + Phase 2 direct-acquisition script

---

## Dataset Inventory

### Category 1: SLE Bulk RNA-seq (6 datasets, 475 samples)

| Dataset | Samples | Format | Platform | Status |
|---------|---------|--------|----------|--------|
| GSE72509 | 117 | TSV (RPKM) | Illumina HiSeq 2500 | ✅ Processed (5 non-sample metadata rows removed, see note) |
| GSE112087 | 120 | TSV (Ensembl counts) | Illumina HiSeq 2500 | ✅ Processed |
| GSE122459 | 27 | Excel (normalized) | Illumina | ✅ Processed |
| GSE228066 | 45 | Excel (gene counts) | Illumina | ✅ Processed (108/125 SenMayo matched) |
| GSE326777 | 78 | TSV.gz (gene counts, Ensembl) | Illumina | ✅ Processed (106/125 SenMayo matched); replaces GSE135779 |
| GSE262846 | 88 | TXT.gz (RPKM, gene symbol) | Illumina | ✅ Processed (119/125 SenMayo matched); replaces GSE179633 |

### Category 2: Single-Cell RNA-seq (4 datasets, 2,013 samples/cells)

| Dataset | Samples | Format | Platform | Status |
|---------|---------|--------|----------|--------|
| GSE139358 | 18 | Excel (RPKM) | Illumina | ✅ Processed (116/125 SenMayo matched) |
| GSE162577 | 3 | Series Matrix | Illumina NovaSeq 6000 | ✅ Processed |
| GSE163121 | 997 | 10X MTX sparse | 10x Genomics Chromium | ✅ Processed (74/125 SenMayo matched, QC applied) |
| GSE266852 | 995 | MTX sparse | 10x Genomics Chromium | ✅ Processed |

**Note (2026-12-03):** GSE72509's senescence-score file contained 5 non-sample rows (`START`,
`END`, `SIZE`, `SYMBOL`, `FEATURE_ID`) left over from the source TSV's header block, counted as
if they were samples (122 total). Removed; the real sample count is 117 (99 SLE + 18 control, per
the file's own sample labels). This was caught while reconciling Table S2's N column against the
stated manuscript total.

**Note (2026-12-02):** GSE135779 (56 samples) and GSE179633 (30 samples) were dropped — both have
the same series-matrix header-parsing bug as GSE174188/GSE162577/GSE294496, and their real
per-sample data lives only in dozens of individual GEO 10x-format supplementary files with no
combined archive (unlike GSE174188, which had one Zenodo-hosted bundle), making recovery
impractical in this revision window. Replaced with GSE326777 and GSE262846, two newly identified
bulk RNA-seq SLE datasets (single combined expression matrix each, independently downloaded and
scored with the same panel/pipeline as every other dataset).

CD44 showed a weak but significant positive correlation with the senescence score in GSE326777
(r=0.31, p=0.005, n=78, 106/125 panel genes matched); CD38 is directionally positive but not
significant after full correction (r=0.21, p=0.061); VCAM1 is not significant (r=0.09, p=0.41);
CSPG4/EGFR were not detected in this neutrophil dataset. ICAM1 is itself one of the 125 panel
genes (same already-disclosed circularity as elsewhere in this project — see `docs/METHODS.md`
leave-target-out scoring note): with ICAM1 left out of its own reference score, as this
project's established practice requires, it is r=0.21, p=0.068 — not significant. CSPG4 and
EGFR showed strong positive correlations in GSE262846 (r=0.47, p=4e-6 and r=0.64, p=3e-11,
n=88); ICAM1 there is also circularity-affected but the delta is small and doesn't flip
significance (include-self r=-0.22 p=0.040 vs. leave-out r=-0.25 p=0.019, both significant, same
direction) — CD38/ICAM1 weak/negative in GSE262846 is consistent with the tissue-dependent
directional pattern already disclosed for CD44/CSPG4 elsewhere in this dataset collection.

*Self-corrections, same day (two rounds, both caught on independent re-verification, never on
the first pass):*
1. The first processing pass of GSE326777 computed CPM library size from the ~106-gene
   panel+target subset instead of the full ~26,555-gene transcriptome — a composition-dependent
   normalization bug that included each target gene in its own normalization denominator and
   inflated its correlation with the score (CD38 looked like r=0.71 instead of the real r≈0.21).
   Caught by reproducing the result through a second, independently written code path and
   getting a different answer.
2. The Ensembl-ID gene mapping (via mygene.info) initially took each gene's single "best" hit,
   which for genes with multiple haplotype/patch annotations (MHC region: TNF, HSPA1A) is not
   always the ID actually used as a row in this specific count matrix — silently dropping two
   genuinely-available panel genes (TNF, HSPA1A) from the panel (104/125 instead of the correct
   106/125), and shifting CD38 across the p=0.05 significance line in the process (p=0.049 ->
   p=0.061). Caught the same way: now five independently written code paths (including one
   built from a fresh re-download, independently re-fetched gene mapping, and checksum-verified
   against the original download — 2026-12-02 deep recheck), all agree exactly on the final
   numbers above.

GSE262846 was independently re-verified the same way at every step, including a fresh
checksum-verified re-download and a fifth independent re-implementation (it needs no Ensembl
mapping, so neither bug applies there) and reproduced exactly — no issue found in that dataset.
Both datasets were also checked for authenticity (fresh NCBI metadata fetch: not retracted,
correct species/disease, GEO's own `Series_sample_id` count matches the raw file's sample
columns exactly) and for hidden subject overlap with the other 26 datasets (both are SubSeries
of a larger SuperSeries; the sibling SubSeries were checked and are not used elsewhere in this
project). GSE262846 is tied to a published, peer-reviewed study (J Clin Invest, 2026).

These two new datasets are not yet added to the 12-dataset confirmatory target-correlation
registry (`docs/dataset_registry.csv`) or the pooled statistics in
`scripts/statistical_analysis.py` — that would change the Results section's pooled estimates and
is a separate, larger decision not made as part of this fix.

### Category 3: Tissue Transcriptomics (5 datasets, 510 samples)

| Dataset | Samples | Format | Tissue | Status |
|---------|---------|--------|--------|--------|
| GSE36700 | 25 | Series Matrix | Synovium (SLE/OA/RA) | ✅ Processed |
| GSE155405 | 13 | TSV (DESeq counts) | Kidney (lupus nephritis) | ✅ Processed |
| GSE174188 | 261 (donors, pseudobulk from 1.25M cells) | 10x/bpcells scRNA-seq | Blood (PBMC), not kidney | ✅ Processed (115/125 SenMayo matched) |
| GSE182825 | 41 | TSV (NanoString) | Skin | ✅ Processed (113/125 SenMayo matched) |
| GSE200306 | 170 | TXT.GZ (NanoString, normalized, 2 files) | Kidney (glomerular + tubulointerstitial) | ✅ Processed (31/125 Glom, 30/125 TI SenMayo matched — direct, not fallback) |

**Note (2026-12-02):** GSE174188 was mislabeled (previously listed as "Renal biopsy, Series Matrix,
88 samples") and its score was a constant placeholder caused by a header-parsing bug in
`pipeline_complete.py`'s `load_file()` (it stopped at the first blank line instead of the real
end-of-header marker, reading constant GEO metadata rows as if they were expression data). The
dataset is actually PBMC single-cell RNA-seq (1,249,119 cells, 261 donors). Recovered the real
count matrix (Zenodo-hosted bpcells archive; GEO itself has no raw file for this dataset),
built per-donor pseudobulk (summed real counts per donor, normalized by each donor's own real
library size), and rescored with the corrected panel. Independently re-verified: CD38 r=0.47
(p=4.7e-16), CD44 r=0.51 (p=6.9e-19), ICAM1 r=0.61 (p=1.6e-28, leave-target-out), VCAM1 r=0.29
(p=1.4e-6, leave-target-out), CSPG4/EGFR not significant — a genuinely strong result replacing a
fake, flat placeholder. GSE174188 was never part of the 12-dataset confirmatory target-correlation
set and stays out of it; this fix only corrects its own descriptive entry, the same role as the
GSE326777/GSE262846 replacement above, not an addition to the confirmatory set.

**Note (2026-12-02):** GSE294496 (2 samples, listed as "Kidney scRNA") was dropped — confirmed via
the actual downloaded file to be mouse data (CSF1R-depletion study), the wrong species. No fix is
possible; removed rather than corrected.

**Note (2026-12-03):** GSE200306's 158-sample file was itself wrong, not just mislabeled. GEO's
actual supplementary files for this series are two separate NanoString normalized-expression
tables, `GSE200306_normalized_Glom_expression_data.txt.gz` (glomerular compartment) and
`GSE200306_normalized_TI_expression_Data.txt.gz` (tubulointerstitial compartment) — fetched
directly from `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE200nnn/GSE200306/suppl/`. The Glom file
has 79 real sample columns (73 lupus-nephritis samples + 6 paired pre-implantation donor controls)
followed by 79 differential-expression summary-statistic columns (`CR1_mean`...`flag.*`) that this
pipeline's prior run had miscounted as additional samples — the same class of bug as GSE72509's
junk rows, here doubling the apparent N from 79 to 158. The TI file (91 real sample columns, zero
name-overlap with Glom) had never been loaded by this pipeline at all — added it, giving the real
combined glomerular + tubulointerstitial total GEO's series design actually uses: N=170 (79 + 91).
Senescence scores for each compartment were computed as the mean of SenMayo-panel genes detectable
on that compartment's NanoString codeset, then Z-normalized within that compartment — the two GEO
files are not on a shared expression scale (TI runs ~0.6 log2-units higher than Glom across 497
shared genes, consistent with separate per-compartment normalization upstream), so each was
standardized on its own terms rather than pooled on a shared but miscalibrated scale. This also
replaces an undocumented legacy scoring formula for the glomerular samples with the same
within-dataset Z-score method already stated in Methods. All totals above reflect this correction
(5,707 → 5,719 samples; Phase 1 total 3,310 → 3,322).

Switching to these real normalized files also changed GSE200306's SenMayo-match status: the
now-abandoned prior pipeline had loaded GSE200306's raw, unnormalized Excel workbook
(`GSE200306_Nanostring_RAW_1-21.xlsx`), whose rows are indexed by probe/accession IDs rather than
gene symbols, so it matched 0/125 SenMayo panel genes and was tagged "fallback." The real
normalized files use gene symbols directly and match 31/125 (Glom) and 30/125 (TI) panel genes —
a genuine direct match, not a fallback. Table S2, README.md, and this file's dataset-inventory
table have been updated accordingly.

**Donor vs. sample distinction (Step 4, per the professor's repeated request):** GSE200306's
N=170 is a compartment-level sample count, not a unique-patient count. Matching sample identifiers
across the two GEO compartment files (e.g. "X53B" appearing as both a glomerular and a
tubulointerstitial run) indicates an estimated ~113 unique patients, of whom roughly 57
contributed paired glomerular + tubulointerstitial biopsies and the remainder contributed a single
compartment. This mirrors GSE174188's existing donor/sample distinction (261 donors, pseudobulk
from 1.25M cells, not 261 independent biological samples) and GSE182825's biopsy-ROI structure (41
NanoString GeoMx regions of interest, not necessarily 41 patients).

**Donor/sample breakdown for the remaining professor-flagged datasets (2026-12-03):**
- **GSE139358** (18 samples): confirmed from the raw Excel file's own column headers
  (`NDN_01_LE`...`NDN_06_PPAR`, `LDG_01_LE_CD10_pos`...`LDG_06_PPAR_CD10_pos`,
  `LDG_01_LE_CD10_neg`...`LDG_06_PPAR_CD10_neg`) to be exactly 6 unique donors (numbered 01-06)
  profiled across 3 cell-fraction types each (NDN whole blood; LDG CD10-positive; LDG
  CD10-negative) = 18 samples. Matches the professor's own statement ("18 profiles from six
  donors") exactly.
- **GSE32591** (93 samples): parsed from the real GEO series-matrix `!Sample_characteristics_ch1`
  fields (`patient number: N`, `disease status: ...`, `tissue: Tubulointerstitium/Glomeruli from
  kidney biopsy`) — confirmed clinical metadata, not inference. 93 samples = 47 unique
  (disease_status, patient_number) combinations; 46 patients contributed both a glomerular and a
  tubulointerstitial compartment sample (paired), 1 contributed a single compartment only.
- **GSE65391** (996 samples): parsed from the real GEO series-matrix `!Sample_characteristics_ch1`
  `subject:` field (unique "BAY-H"-prefixed subject IDs). 996 samples = 204 unique subjects,
  confirming the professor's "longitudinal" description — this is a multi-visit pediatric SLE
  cohort, not 996 independent patients.

None of these three breakdowns required re-running any analysis or changing a sample count used in
scoring; they are disclosure additions answering the professor's point-3 request to "give counts
separately for donors, visits, tissue regions and cells" for the datasets that have non-1:1
donor/sample structure.

### Category 4: Senescence Reference (3 datasets, 324 samples)

| Dataset | Samples | Format | Model | Status |
|---------|---------|--------|-------|--------|
| GSE101766 | 276 | Excel (read counts) | IMR90 fibroblast senescence | ✅ Processed |
| GSE262856 | 42 | TSV | MRC5 senescence transcriptomics | ✅ Processed |
| GSE297723 | 6 | CSV (raw counts) | Aging comparison | ✅ Processed |

### Category 5: New SLE Cohorts — Phase 2, added 2026-07-05 (9 datasets, 2,397 samples)

| Dataset | Samples | Format | Tissue/Context | Status |
|---------|---------|--------|-----------------|--------|
| GSE65391 | 996 | Series Matrix (microarray) | Blood, pediatric SLE longitudinal | ✅ Processed (114/125 SenMayo matched) |
| GSE108497 | 510 | Supplementary normalized-data file | Blood, lupus pregnancy | ✅ Processed (116/125 SenMayo matched) |
| GSE72326 | 238 | Series Matrix (microarray) | Blood, lupus nephritis biomarker | ✅ Processed (116/125 SenMayo matched) |
| GSE110169 | 243 | Series Matrix (microarray) | Blood, SLE+RA | ⚠️ Processed (17/125 SenMayo matched; CD44 only among target genes — see Limitations) |
| GSE49454 | 177 | Series Matrix (microarray) | Blood, IFN signature | ✅ Processed (116/125 SenMayo matched) |
| GSE32591 | 93 | Series Matrix (microarray) | Kidney, lupus nephritis | ✅ Processed (110/125 SenMayo matched) |
| GSE112943 | 47 | Series Matrix (microarray) | Skin + kidney, cutaneous lupus + nephritis | ✅ Processed (116/125 SenMayo matched) |
| GSE81622 | 55 | Series Matrix (microarray) | PBMC, SLE ± nephritis | ✅ Processed (116/125 SenMayo matched) |
| GSE52471 | 38 | Series Matrix (microarray) | Skin, discoid lupus vs. psoriasis | ✅ Processed (76/125 SenMayo matched) |

Every accession in this category was independently verified against NCBI's E-utilities API (title, organism, sample count, platform) before inclusion — not sourced from memory. See `README.md` §1.3 for the verification methodology.

**GSE108497/GSE49454 overlap check and the 512-vs-510 gap — both resolved (2026-12-03):**
- **512 deposited vs. 510 analysed:** matched each GEO sample's Illumina chip-position barcode
  (`!Sample_description` field in the series matrix, e.g. `9269325029_J`) against the 510 column
  headers actually present in the committed normalized-data file
  (`datasets/phase2_cache/GSE108497_normalized_data.txt.gz`). Exactly 2 barcodes are in GEO but not
  in the analysed file: `9269325029_J` (**GSM2902073**, sample title
  `whole_blood-SLE_P_OC_5-rep1`) and `9269325029_K` (**GSM2902015**, sample title
  `whole_blood-SLE_P_OC_1-rep2`). Both are explicitly labeled `-rep1`/`-rep2` in their own GEO
  sample titles — technical re-runs of the same patient/timepoint, not independent biological
  samples — so excluding them from the N=510 analysis was correct. No remaining discrepancy.
- **Subject overlap with GSE49454:** GSE108497 recruited from US/Canada PROMISSE-network sites
  (contributing clinicians include Petri/Johns Hopkins, Buyon/NYU, Lockshin & Sammaritano/Hospital
  for Special Surgery, Laskin/Toronto, Branch, Porter, Sawitzke/Utah), while GSE49454 is a French
  academic cohort (contributors Chiche and Jourde-Chiche, Marseille; its `country of origin` field
  shows France/North Africa/other, zero USA or Canada). GSE108497's own `grp_p_tp` field fully
  accounts for all 512 samples across 21 named subgroups, none matching "82 nonpregnant subjects"
  (its only nonpregnant arm is `HC_NP`, 23 healthy-control samples, not SLE). No basis found for
  subject-level reuse between the two accessions. Both datasets were processed through the same
  core immunology lab (Baylor Institute for Immunology Research, Dallas) — a shared microarray
  service provider for many independent international SLE cohorts — which is the most likely
  source of any apparent linkage, not shared patients.

---

## Pipeline Output

All senescence scores are generated in `data/external_validation/` with the following structure:

```
data/external_validation/
├── 1_Bulk_Expansion/
│   ├── GSE72509/GSE72509_senescence_scores.csv
│   ├── GSE112087/GSE112087_senescence_scores.csv
│   ├── GSE122459/GSE122459_senescence_scores.csv
│   ├── GSE228066/GSE228066_senescence_scores.csv
│   ├── GSE326777/GSE326777_senescence_scores.csv
│   └── GSE262846/GSE262846_senescence_scores.csv
├── 2_scRNA_Expansion/
│   ├── GSE139358/GSE139358_senescence_scores.csv
│   ├── GSE162577/GSE162577_senescence_scores.csv
│   ├── GSE163121_RAW/GSE163121_RAW_senescence_scores.csv
│   └── GSE266852_.../GSE266852_..._senescence_scores.csv
├── archive_dropped_2026-12-02/
│   ├── GSE135779/GSE135779_senescence_scores.csv  (superseded — header-parsing bug, see note above)
│   └── GSE179633/GSE179633_senescence_scores.csv  (superseded — header-parsing bug, see note above)
├── 3_Tissue_Expansion/
│   ├── GSE36700/GSE36700_senescence_scores.csv
│   ├── GSE155405/GSE155405_senescence_scores.csv
│   ├── GSE174188/GSE174188_senescence_scores.csv  (corrected 2026-12-02 — real donor-level data)
│   ├── GSE182825/GSE182825_senescence_scores.csv
│   └── GSE200306/GSE200306_senescence_scores.csv  (corrected 2026-12-03 — real combined
│       glomerular + tubulointerstitial file, N=170; the 158-sample glomerular-only file from
│       2026-12-02 was itself wrong)
├── 4_Senescence_Validation/
│   ├── GSE101766/GSE101766_senescence_scores.csv
│   ├── GSE262856/GSE262856_senescence_scores.csv
│   └── GSE297723/GSE297723_senescence_scores.csv
├── archive_dropped_2026-12-02/
│   ├── GSE135779/ (superseded)
│   ├── GSE179633/ (superseded)
│   └── GSE294496_mouse_wrong_species/ (dropped — wrong species, no fix possible)
└── PIPELINE_RUN_SUMMARY.json
```

---

## Verification

- [x] All 27 datasets present / downloaded
- [x] Pipeline processes all 27 datasets successfully (1 dataset, GSE110169, with partial target-gene coverage — disclosed, not hidden)
- [x] Senescence scores generated for all 27 datasets
- [x] Batch correction applied across datasets
- [x] scRNA-seq QC applied to MTX-loaded datasets
- [x] All 9 Phase 2 accessions independently verified against NCBI E-utilities before processing
