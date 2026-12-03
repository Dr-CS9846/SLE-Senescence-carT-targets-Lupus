"""
Reproduces the Methods.md disclosed sensitivity check (2026-12-02): does the
CD38+CD44+CSPG4 combined target score on GSE228066 correlate with a senescence
score built from the real, literal MSigDB SenMayo gene list, or only with our
own curated 125-gene panel?

Recovered/rewritten 2026-12-03: the original script of this name and the
companion reference file (senmayo-reference-map.csv) were run ad hoc outside
this repo and never committed, so the r=0.638 / r=0.133 figures quoted in
docs/METHODS.md were not reproducible from repo contents alone. This version
recomputes all candidate variants directly from the committed data so the
exact source of each number is explicit and checkable.
"""
import os
import shutil
import numpy as np
import pandas as pd
from scipy import stats

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, 'results', 'tables')

SENMAYO_REF_PATH = os.path.join(REPO_ROOT, 'data', 'senmayo_reference_map.csv')
# One-time copy from the external handoff folder if not already committed.
EXTERNAL_REF = (r"D:\New folder\Research\53. Zeshan Gondal\9. Lupus Reverse_Nov 23, 2026"
                 r"\LUP-26-366_2026-11-25\Uploads\3. Observations"
                 r"\LUP-26-366-Inkspire-working-kit_Friend\handoff\senmayo-reference-map.csv")
if not os.path.exists(SENMAYO_REF_PATH) and os.path.exists(EXTERNAL_REF):
    shutil.copy(EXTERNAL_REF, SENMAYO_REF_PATH)


def load_gse228066_expr():
    expr_path = os.path.join(REPO_ROOT, 'datasets', 'GSE228066_gene.xlsx')
    df = pd.read_excel(expr_path)
    df = df.set_index(df.columns[0])
    df = df.apply(pd.to_numeric, errors='coerce').dropna(how='all', axis=0).dropna(how='all', axis=1)
    sums = df.sum(axis=0).replace(0, 1)
    expr = np.log2((df.div(sums, axis=1) * 1e6) + 1)
    return expr


def raw_mean_score(expr, genes):
    present = [g for g in genes if g in expr.index]
    return expr.loc[present].mean(axis=0), present


def main():
    expr = load_gse228066_expr()

    score_path = os.path.join(REPO_ROOT, 'data', 'external_validation', '1_Bulk_Expansion',
                               'GSE228066', 'GSE228066_senescence_scores.csv')
    stored_sen = pd.read_csv(score_path, index_col=0).dropna()['Senescence_Score']
    common = expr.columns.intersection(stored_sen.index)
    expr = expr[common]
    stored_sen = stored_sen.loc[common]

    targets = ['CD38', 'CD44', 'CSPG4']
    avail_targets = [t for t in targets if t in expr.index]
    combined = expr.loc[avail_targets].T.mean(axis=1)

    r_vs_stored, p_vs_stored = stats.spearmanr(combined, stored_sen)
    print(f"[sanity check] combined vs manuscript's stored Senescence_Score: "
          f"r={r_vs_stored:.4f}, p={p_vs_stored:.6f}, n={len(common)} "
          f"(expect ~0.576, the manuscript's primary number)")

    current_panel = pd.read_csv(os.path.join(REPO_ROOT, 'data', 'senmayo_125genes.csv'))['Gene'].tolist()
    curated_fresh, genes_used_fresh = raw_mean_score(expr, current_panel)
    r_curated_fresh, p_curated_fresh = stats.spearmanr(combined, curated_fresh)
    print(f"[curated panel, current/deduped, recomputed fresh] "
          f"r={r_curated_fresh:.4f}, p={p_curated_fresh:.6f}, genes_used={len(genes_used_fresh)}")

    v1_panel_path = os.path.join(REPO_ROOT, 'data', 'archive', 'senmayo_125genes_v1_original_frozen.csv')
    v1_panel = pd.read_csv(v1_panel_path)['Gene'].tolist()
    curated_v1, genes_used_v1 = raw_mean_score(expr, v1_panel)
    r_curated_v1, p_curated_v1 = stats.spearmanr(combined, curated_v1)
    print(f"[curated panel, v1/pre-dedup] "
          f"r={r_curated_v1:.4f}, p={p_curated_v1:.6f}, genes_used={len(genes_used_v1)}")

    if os.path.exists(SENMAYO_REF_PATH):
        literal_senmayo_genes = pd.read_csv(SENMAYO_REF_PATH)['Gene'].tolist()
        literal_sen, genes_used_lit = raw_mean_score(expr, literal_senmayo_genes)
        r_literal, p_literal = stats.spearmanr(combined, literal_sen)
        print(f"[literal MSigDB SenMayo list, {len(literal_senmayo_genes)} genes] "
              f"r={r_literal:.4f}, p={p_literal:.6f}, genes_used={len(genes_used_lit)}")
    else:
        r_literal, p_literal, genes_used_lit = None, None, None
        print("[literal MSigDB SenMayo list] reference file not found, skipped")

    out = pd.DataFrame([
        {'variant': 'manuscript_primary_stored_score', 'r': round(float(r_vs_stored), 4),
         'p': round(float(p_vs_stored), 6), 'n_genes_used': None},
        {'variant': 'curated_panel_current_deduped_fresh', 'r': round(float(r_curated_fresh), 4),
         'p': round(float(p_curated_fresh), 6), 'n_genes_used': len(genes_used_fresh)},
        {'variant': 'curated_panel_v1_pre_dedup', 'r': round(float(r_curated_v1), 4),
         'p': round(float(p_curated_v1), 6), 'n_genes_used': len(genes_used_v1)},
        {'variant': 'literal_msigdb_senmayo', 'r': round(float(r_literal), 4) if r_literal is not None else None,
         'p': round(float(p_literal), 6) if p_literal is not None else None,
         'n_genes_used': len(genes_used_lit) if genes_used_lit is not None else None},
    ])
    out.to_csv(os.path.join(OUT_DIR, 'stat_senmayo_literal_vs_curated.csv'), index=False)
    print()
    print(out.to_string(index=False))


if __name__ == '__main__':
    main()
