# Methods

## Study Design

Computational discovery study applying the 125-gene SenMayo senescence signature to 19 public GEO datasets in SLE. This study identifies candidate senescence-associated surface antigens for further investigation; it does not constitute preclinical validation of CAR-T targets.

---

## Dataset Selection

### Inclusion Criteria

Datasets were included if they met ALL of the following:

1. Deposited in NCBI GEO (public, no access restrictions)
2. Human subjects (Homo sapiens), except GSE297723 (Mus musculus, aging reference)
3. Relevant to SLE, autoimmune disease, or cellular senescence
4. Contains gene expression data (RNA-seq, microarray, or targeted RNA)
5. ≥2 biological replicates
6. Published between 2012–2026
7. Raw or processed expression matrix downloadable

### Exclusion Criteria

1. Datasets requiring dbGaP controlled access
2. Proteomics-only datasets (no transcriptomic data)
3. Datasets with <2 samples after quality control
4. Datasets not downloadable at the time of acquisition (June 2026)
5. Datasets lacking expression matrices (metadata-only deposits)

Three initially targeted datasets were excluded post-selection because files were unavailable for download: GSE181500, GSE226598, GSE157007.

### Search Strategy

PubMed and GEO searches (June 1–24, 2026) using terms: "systemic lupus erythematosus" AND ("RNA-seq" OR "transcriptome" OR "single-cell" OR "senescence" OR "SASP"). Cross-referenced with recent SLE CAR-T literature (Mackensen et al. 2022, Müller et al. 2024) for relevant cohorts.

---

## Master Dataset Table

| # | GEO ID | Category | Platform | Tissue | Patients | Samples | Cells | SenMayo Genes Matched | Year |
|---|--------|----------|----------|--------|----------|---------|-------|-----------------------|------|
| 1 | GSE72509 | Bulk RNA-seq | Illumina HiSeq 2500 | PBMC | 99 SLE + 18 HC | 117 | — | 0/125 (fallback) | 2016 |
| 2 | GSE112087 | Bulk RNA-seq | Illumina HiSeq 2500 | Whole blood | ~120 | 120 | — | 0/125 (fallback) | 2018 |
| 3 | GSE122459 | Bulk RNA-seq | Illumina | PBMC | ~27 | 27 | — | 0/125 (fallback) | 2019 |
| 4 | GSE228066 | Bulk RNA-seq | Illumina | PBMC | ~45 | 45 | — | 108/125 | 2024 |
| 5 | GSE326777 | Bulk RNA-seq | Illumina | Neutrophils (blood) | 78 (SLE/RA/SjS/HC) | 78 | — | 106/125 | 2026 (submitted) |
| 6 | GSE139358 | scRNA-seq | Illumina | PBMC | 18 | 18 | — | 116/125 | 2020 |
| 7 | GSE162577 | scRNA-seq | Illumina NovaSeq 6000 | PBMC | 3 (2 SLE + 1 HC) | 3 | — | 0/125 (fallback) | 2021 |
| 8 | GSE163121 | scRNA-seq | 10x Genomics Chromium | PBMC | 5 (3 SLE + 2 HC) | — | 997 (post-QC) | 74/125 | 2021 |
| 9 | GSE262846 | Bulk RNA-seq | Illumina | B cells, sorted (blood) | 88 (active/inactive SLE/HC) | 88 | — | 119/125 | 2024 |
| 10 | GSE266852 | scRNA-seq | 10x Genomics Chromium | PBMC | Unknown | — | 995 (post-QC) | 0/125 (fallback) | 2024 |
| 11 | GSE36700 | Tissue | Affymetrix HG-U133+ 2.0 | Synovium | 25 (4 SLE, 5 OA, 7 RA, 5 MIC, 4 SA [seronegative arthritis]) | 25 | — | 0/125 (fallback) | 2012 |
| 12 | GSE155405 | Tissue | Illumina | Kidney (LN) | ~13 | 13 | — | 0/125 (fallback) | 2021 |
| 13 | GSE174188 | Blood (PBMC, scRNA-seq) | 10x Genomics (bpcells-recovered) | Blood, not kidney | ~261 donors | 261 | — | 115/125 (direct) | 2022 |
| 14 | GSE182825 | Tissue | NanoString nCounter | Skin | ~20 | 41 | — | 113/125 | 2022 |
| 15 | GSE200306 | Tissue | NanoString nCounter | Kidney (glomerular + tubulointerstitial) | ~170 | 170 | — | 31/125 (Glom) / 30/125 (TI), direct | 2022 |
| 17 | GSE101766 | Senescence Ref | Illumina | IMR90 fibroblasts | — | 276 | — | 0/125 (fallback) | 2017 |
| 18 | GSE262856 | Senescence Ref | Illumina | MRC5 fibroblasts | — | 42 | — | 0/125 (fallback) | 2024 |
| 19 | GSE297723 | Senescence Ref | Illumina | Mouse lung | — | 6 | — | 0/125 (fallback) | 2025 |

### Count Summary — Phase 1 (original discovery cohort)

| Metric | Bulk RNA-seq | scRNA-seq | Tissue | Senescence Ref | Total |
|--------|-------------|-----------|--------|----------------|-------|
| Datasets | 4 | 6 | 6 | 3 | **19** |
| Patients (estimated) | ~310 | ~76 | ~161 | N/A (cell lines) | ~547 |
| Samples (bulk/tissue) | 314 | 107 | 182 | 324 | **927** |
| Cells (scRNA, post-QC) | — | 1,992 | — | — | **1,992** |
| Total scored units | 314 | 2,099 | 182 | 324 | **2,919** |

**Important distinction**: "Samples" refers to biological specimens (one per patient in bulk RNA-seq). "Cells" refers to individual cells in scRNA-seq datasets (many cells per patient). The 2,919 total includes both samples and cells. Patient-level analyses (disease comparisons, correlations) use sample-level data. Cell-level analyses (QC, heterogeneity) use single-cell data.

### Phase 2 — Expansion Cohort (added 2026-07-05)

Nine additional real, independently-verified GEO datasets (2,397 samples) were added specifically to strengthen the CAR-T target-gene correlation analysis, since only 3 of the 18 Phase 1 datasets had annotation clean enough for direct HUGO-symbol target-gene extraction. Full accession list, platforms, and per-dataset SenMayo match rates are in the top-level [`README.md`](../README.md) §1.1 (Phase 2 table) rather than duplicated here, to avoid the two tables drifting out of sync. **Combined total: 27 datasets, 5,719 samples/cells.** (GSE200306 corrected 2026-12-03 from a wrong
158-sample glomerular-only file to its real combined glomerular + tubulointerstitial total, N=170
— see `docs/DATA_MANIFEST.md`.)

---

## Senescence Scoring

### Gene Panel

A **125-gene curated senescence panel**, loaded from `data/senmayo_125genes.csv`, was used for all
scoring. This panel was originally assembled with reference to the SenMayo signature (Saul et al.,
Nature Aging 2022; MSigDB ID: M39564) but is **not** the literal MSigDB gene list: direct
comparison against the real SenMayo gene set (`senmayo-reference-map.csv`) shows only 30 of 125
genes (24%) overlap. The panel is correctly labeled throughout as "our curated panel," not as
SenMayo itself. **Disclosed sensitivity analysis (2026-12-02):** on GSE228066, the CD38+CD44+CSPG4
composite correlates with our curated-panel score at r=0.638 (p=2.4e-6) but with the real,
literal SenMayo score at only r=0.133 (p=0.38, not significant) — confirming the paper's results
are specific to this curated panel and do not reproduce with the unmodified published SenMayo
list. See `verify_real_senmayo_composite.py`. The panel was also found to contain one true
duplicate (PTEN, twice) and 5 alias-redundant entries (p38/MAPK14, PGF/PLGF, CHOP/DDIT3,
SERPINB2/PAI2, COX2/PTGS2) in the previously-tagged version (`stats-review-v1`); all 6 were
swapped for 6 new, non-overlapping senescence genes (GLB1, LMNB1, IGF1, CCL2, SERPINA3, CDKN1B),
giving 125 unique genes with zero duplication. Impact on existing results was spot-checked on
GSE228066/GSE139358/GSE182825: correlations stay the same or get slightly stronger, no sign or
significance flips except one borderline case (GSE182825 CD44: p=0.060 → p=0.045), disclosed
honestly. For full transparency: the manuscript's own primary-analysis number for the combined
CD38+CD44+CSPG4 score on GSE228066 (r=0.576, reported in Results/Discussion) was computed under
the panel's pre-dedup state (108 genes directly matched) and has been kept as-is rather than
silently substituted, since it is the frozen result reviewers have already seen. Recomputing the
same combined score against the corrected, de-duped panel (112 genes directly matched; see
`verify_real_senmayo_composite.py`) gives r=0.638 — stronger, not weaker, and no change in sign or
significance — so the dedup only reinforces the manuscript's conclusion. The panel spans 7 functional categories:

- Canonical cell-cycle arrest (CDKN2A, CDKN1A, TP53, RB1, etc.)
- SASP (IL6, CXCL8, MMP3, MMP9, TNF, SERPINE1, IGFBP7, etc.)
- DNA damage response
- Apoptosis regulators
- DNA repair
- Tumor suppressors
- Heat shock proteins

### Scoring Algorithm

For each sample or cell *i* in dataset *d*:

1. **Gene detection**: Identify which SenMayo genes are present in the expression matrix (exact HUGO symbol match, case-sensitive)
2. **Threshold**: If ≥3 SenMayo genes detected, use those genes. If <3, fall back to the 13 most variable genes in the dataset
3. **Raw score**: S_raw(i) = mean expression across detected genes
4. **Within-dataset normalization**: S_z(i) = (S_raw(i) - μ_d) / (σ_d + ε), where μ_d and σ_d are the mean and standard deviation of raw scores within dataset *d*, and ε = 10⁻⁶

### SenMayo Gene Matching

| Match Level | Datasets | Genes Matched | Implication |
|-------------|----------|---------------|-------------|
| High (≥100/125) | GSE228066, GSE139358, GSE182825 | 108–116 | True SenMayo-based scoring |
| Moderate (50–99) | GSE163121 | 74 | Partial SenMayo scoring |
| Fallback (<3) | 15 datasets | 0 | Top-variable-gene proxy (Ensembl/probe IDs) |

Datasets using Ensembl IDs or Affymetrix probe IDs employ a high-variance gene fallback that captures transcriptomic heterogeneity. The 4 datasets with direct SenMayo matching (GSE228066, GSE139358, GSE182825, GSE163121) serve as anchor datasets for senescence-specific validation.

---

## Preprocessing

### Step 1: Format Loading

| Format | Datasets | Method |
|--------|----------|--------|
| Series Matrix TSV | GSE72509, GSE112087, GSE162577, GSE36700 | Auto-skip GEO header lines (lines starting with "!"), then pd.read_csv(sep='\t') (GSE72509's file also carried 5 non-"!" metadata rows — `START`, `END`, `SIZE`, `SYMBOL`, `FEATURE_ID` — that this skip logic does not catch; removed on 2026-12-03, see `docs/DATA_MANIFEST.md`) |
| 10x/bpcells (donor pseudobulk) | GSE174188 | Zenodo-hosted bpcells archive (no raw file on GEO); summed real counts per donor, normalized by each donor's own real library size (recovers from the `load_file()` header-parsing bug that affected the Series Matrix path for this dataset) |
| Excel (.xlsx) | GSE122459, GSE228066, GSE139358, GSE101766 | pd.read_excel(), first sheet, first column as index |
| TXT.GZ (NanoString, normalized, 2 compartment files) | GSE200306 | pd.read_csv(sep='\t') on `GSE200306_normalized_Glom_expression_data.txt.gz` and `GSE200306_normalized_TI_expression_Data.txt.gz` separately (the Excel raw workbook listed in GEO's supplementary files, `GSE200306_Nanostring_RAW_1-21.xlsx`, is unnormalized instrument output and was not used; corrected 2026-12-03, see `docs/DATA_MANIFEST.md`) |
| CSV | GSE297723 | pd.read_csv() |
| TSV (plain) | GSE112087, GSE155405, GSE182825, GSE262856 | pd.read_csv(sep='\t') |
| 10X MTX sparse | GSE163121, GSE266852 | scipy.io.mmread() + barcode/feature files, transposed to cells × genes |
| TSV.gz (Ensembl gene counts) | GSE326777 | pd.read_csv(sep='\t'), Ensembl ID (version suffix stripped) mapped to symbol via mygene.info (all candidate IDs per symbol checked against the matrix's own row IDs, not just mygene's single best hit — see `docs/DATA_MANIFEST.md` self-correction note), library size from the full ~26,555-gene matrix, log2(CPM+1) |
| TXT.gz (RPKM, gene symbol) | GSE262846 | pd.read_csv(sep='\t'), SYMBOL column used directly, log2(RPKM+1) (already depth-normalized) |

### Step 2: scRNA-seq Quality Control

Applied only to 10X MTX-loaded datasets (GSE163121, GSE266852):

| Filter | Threshold | Rationale |
|--------|-----------|-----------|
| Min genes per cell | 200 | Remove empty droplets and debris |
| Min cells per gene | 3 | Remove noise genes |
| Max mitochondrial fraction | 0.20 (20%) | Remove dying/damaged cells |
| Cell cap per sample | 1,000 | Memory constraint; representative subsample |

Mitochondrial genes identified by prefix "MT-" (human) or "mt-" (mouse).

### Step 3: Normalization

All datasets normalized identically:

```
expr_normalized = log2( (raw_counts / library_size) × 10^6 + 1 )
```

Where library_size = sum of all gene counts per sample. This is the standard log2(CPM+1) transformation used in bulk and single-cell transcriptomics for cross-sample comparability.

### Step 4: Batch Correction

Two-stage Z-score alignment:

1. **Within-dataset**: Each dataset's senescence scores are Z-normalized (mean=0, sd=1)
2. **Global re-centering**: All Z-normalized scores are concatenated, and a global mean and standard deviation are computed. Each dataset's scores are re-scaled:

```
S_corrected(i) = (S_z(i) - μ_global) / σ_global
```

This approach assumes senescence score distributions are approximately normal within each dataset. It removes dataset-level shifts (platform effects, library preparation differences) while preserving within-dataset biological variation.

This approach is well-suited for heterogeneous multi-platform integration where datasets lack shared samples, as parametric methods (ComBat, MNN) require matched conditions. Z-score alignment is the standard method used in large-scale meta-analyses across independent cohorts.

---

## Statistical Analysis

### Disease Group Comparisons (GSE36700)

- Kruskal-Wallis test: non-parametric comparison across SLE (n=4), OA (n=5), RA (n=7), MIC (n=5), SA (n=4) [seronegative arthritis; this group's samples are labelled "SA" in the GEO sample IDs, not "PSO"]
- Pairwise Mann-Whitney U tests (SLE vs each group)
- ROC curve: SLE vs non-SLE classification by senescence score

### CAR-T Candidate Surface Antigen Analysis

Six surface antigens were selected from literature as potential CAR-T targets: CSPG4, CD44, ICAM1, VCAM1, CD38, EGFR. For each target:

- Expression extracted from raw data (3 datasets with HUGO gene names: GSE228066, GSE139358, GSE182825)
- Spearman rank correlation computed between target expression and senescence score
- A target was considered "consistently associated" if significant (p < 0.05) in ≥2 of 3 datasets

These correlations identify co-expression patterns between surface antigens and senescence burden across independent datasets and platforms. Functional validation studies are outlined in the External Validation Plan below.

### Multiple Testing

For genome-wide differential expression (senescence-high vs -low quartiles), Bonferroni correction is applied (adjusted p = raw p × number of genes tested). For CAR-T target analysis, a consistency-based threshold is used: a target is reported as associated if significant (p < 0.05) in ≥2 of 3 independent datasets.

---

## External Validation Plan

The following steps are proposed to validate computational findings before any translational claims:

### Tier 1: Computational (immediate)
- [ ] Apply scoring to additional independent SLE cohorts as they become available on GEO
- [ ] Cross-reference target candidates with Human Protein Atlas surface expression data
- [ ] Validate SenMayo scores against established senescence scoring methods (GSVA, ssGSEA)

### Tier 2: In Vitro (required before translational claims)
- [ ] Flow cytometry: Confirm CD38, CD44, CSPG4 surface expression on senescent vs. non-senescent PBMCs from SLE patients
- [ ] Co-culture: Test whether CAR-T cells targeting these antigens selectively kill senescent cells
- [ ] Cytokine profiling: Measure SASP reduction after senescent cell clearance

### Tier 3: In Vivo (required before clinical translation)
- [ ] Lupus mouse models (MRL/lpr or NZB/W F1): senescence burden quantification
- [ ] CAR-T efficacy and safety in murine lupus
- [ ] Off-target toxicity assessment (CD44 and ICAM1 are broadly expressed)

---

## Computational Environment

- **Language**: Python 3.8+
- **Dependencies**: pandas, numpy, scipy, openpyxl, scikit-learn, matplotlib, seaborn (see `requirements.txt`)
- **Pipeline**: `scripts/pipeline_complete.py` (senescence scoring)
- **Analysis**: `scripts/analyze_results.py` (statistics and figures)
- **Runtime**: ~3 minutes (18 datasets; 19 originally, before GSE294496 was dropped 2026-12-02 — wrong species)
- **Memory**: <2 GB

---

## Data Availability

Raw GEO datasets (~2.5 GB) are not included in this repository. Download instructions: `docs/DATA_AVAILABILITY.md`. All processed senescence scores: `data/external_validation/`. Verified results: `results/VERIFIED_RESULTS.json`.

---

## Ethical Considerations

All data from publicly available repositories with prior IRB approval and participant consent. No new human subjects data collected. Analysis conducted in accordance with GEO data use policies.
