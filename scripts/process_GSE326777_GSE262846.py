"""
Replacement datasets for GSE135779 / GSE179633 (dropped 2026-12-02; see
docs/DATA_MANIFEST.md for the reason). Both have a single combined expression
matrix supplementary file on GEO, so they avoid the per-sample-download
bottleneck that made GSE135779/GSE179633 impractical to recover.

GSE326777: bulk RNA-seq, neutrophils, SLE/RA/Sjogren's/healthy (n=78).
  Raw file: GSE326777_gene_counts_matrix.tsv.gz (Ensembl gene IDs with version
  suffix, raw counts). Ensembl -> symbol mapping via mygene.info (one-time
  query, cached to gene_mapping_sym2ensg.json), then log2(CPM+1).

GSE262846: bulk RNA-seq, sorted resting-naive/transitional B cells, active vs.
  inactive SLE vs. healthy (n=88). Raw file already has a SYMBOL column and
  RPKM values (already depth-normalized) -> log2(RPKM+1) directly.

Both scored with the same curated 125-gene senescence panel
(data/senmayo_125genes.csv) and the same scoring formula as the rest of the
pipeline (mean of available panel genes' log-normalized expression, Z-scored).
"""
import json
import gzip
import pandas as pd
import numpy as np
from scipy.stats import spearmanr

REPO = r"D:\New folder\Research\53. Zeshan Gondal\Repo\SLE-Senescence-carT-targets-Lupus"
RAW_DIR = r"D:\tmp\replacement_datasets"  # untrusted downloaded files, kept separate from this script
PANEL = pd.read_csv(f"{REPO}/data/senmayo_125genes.csv")["Gene"].tolist()
TARGETS = ["CD38", "CD44", "CSPG4", "ICAM1", "VCAM1", "EGFR"]


def score_and_report(expr_norm, label, out_path):
    avail_panel = [g for g in PANEL if g in expr_norm.index]
    score = expr_norm.loc[avail_panel].mean(axis=0)
    score_z = (score - score.mean()) / (score.std() + 1e-6)
    print(f"\n=== {label} ===")
    print(f"panel genes matched: {len(avail_panel)}/125")
    for t in TARGETS:
        if t not in expr_norm.index:
            print(f"  {t}: NOT FOUND")
            continue
        # ICAM1 and VCAM1 are themselves senescence-panel genes (project-wide
        # circularity finding); use leave-target-out scoring for those two so
        # the target is never correlated against a score that includes it.
        if t in avail_panel:
            avail_this = [g for g in avail_panel if g != t]
            s_this = expr_norm.loc[avail_this].mean(axis=0)
            s_this = (s_this - s_this.mean()) / (s_this.std() + 1e-6)
            flag = " (leave-target-out)"
        else:
            s_this = score_z
            flag = ""
        r, p = spearmanr(expr_norm.loc[t], s_this)
        print(f"  {t}: r={r:.4f} p={p:.4g} n={expr_norm.shape[1]}{flag}")
    score_z.to_csv(out_path, header=["Senescence_Score"])
    print(f"saved -> {out_path}")


def build_ensg_mapping(matrix_ensg_ids):
    """
    mygene.info's default query returns a single 'best' Ensembl ID per
    symbol, but genes with multiple haplotype/patch annotations (MHC region,
    e.g. TNF, HSPA1A) can have several valid Ensembl IDs, and the 'best' one
    is not always the one actually used as a row in a given count matrix.
    Picking that ID blindly silently drops the gene from the panel (caught on
    deep re-check, 2026-12-02: TNF and HSPA1A were silently missing although
    genuinely present in GSE326777's matrix under a different valid ID).
    This asks for ALL candidate IDs per symbol and picks whichever one is
    actually a row in this matrix.
    """
    all_genes = sorted(set(PANEL + TARGETS))
    import urllib.request
    req = urllib.request.Request(
        "https://mygene.info/v3/query",
        data=json.dumps({"q": all_genes, "scopes": "symbol", "fields": "ensembl.gene",
                          "species": "human", "size": 1}).encode(),
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read())
    mapping = {}
    for m in result:
        if "ensembl" not in m or "notfound" in m:
            continue
        ens = m["ensembl"]
        candidates = [e["gene"] for e in ens] if isinstance(ens, list) else [ens["gene"]]
        present = [c for c in candidates if c in matrix_ensg_ids]
        if present:
            mapping[m["query"]] = present[0]
    return mapping


def process_gse326777():
    df = pd.read_csv(f"{RAW_DIR}/GSE326777_gene_counts_matrix.tsv.gz", sep="\t")
    matrix_ensg_ids = set(df["gene_id"].str.split(".").str[0])
    mapping = build_ensg_mapping(matrix_ensg_ids)
    ensg2sym = {v: k for k, v in mapping.items()}
    df["ensg"] = df["gene_id"].str.split(".").str[0]
    df = df.set_index("ensg").drop(columns=["gene_id"])

    # Library size MUST be computed from the full transcriptome (all ~26,555
    # genes), before subsetting to the panel/target genes -- computing it from
    # the subset alone (a bug caught on independent re-check, 2026-12-02) uses
    # a ~28x-too-small, composition-dependent denominator that includes the
    # target gene itself in its own normalization, artificially inflating
    # target-vs-score correlations.
    lib_sizes = df.sum(axis=0).replace(0, 1)

    df = df[df.index.isin(ensg2sym)]
    df.index = [ensg2sym[e] for e in df.index]
    df = df.groupby(df.index).sum()

    expr_norm = np.log2((df.div(lib_sizes, axis=1) * 1e6) + 1)
    score_and_report(
        expr_norm, "GSE326777 (neutrophils, n=78)",
        f"{REPO}/data/external_validation/1_Bulk_Expansion/GSE326777/GSE326777_senescence_scores.csv",
    )


def process_gse262846():
    df = pd.read_csv(f"{RAW_DIR}/GSE262846_GEO_SLEhetHC.rpkm.exon.txt.gz", sep="\t")
    df = df.drop(columns=["ENTREZID", "length"]).set_index("SYMBOL")
    df = df.apply(pd.to_numeric, errors="coerce")
    df = df.groupby(df.index).mean()
    expr_norm = np.log2(df + 1)  # already RPKM, no further depth normalization needed
    score_and_report(
        expr_norm, "GSE262846 (sorted B cells, n=88)",
        f"{REPO}/data/external_validation/1_Bulk_Expansion/GSE262846/GSE262846_senescence_scores.csv",
    )


if __name__ == "__main__":
    process_gse326777()
    process_gse262846()
