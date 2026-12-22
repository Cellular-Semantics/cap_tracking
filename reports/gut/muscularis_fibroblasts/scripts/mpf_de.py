"""DE tables for HGCA v1 Stroma (CAP dataset 3545): Muscularis Propria Fibroblasts.

Wilcoxon rank-sum on the log-normalised .X, per comparison, with a donor
consistency check for the top genes. Writes full TSVs and a workbook.
"""
import sys, warnings
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad

warnings.filterwarnings("ignore")
R = Path(sys.argv[1])
OUT = R / "degs"; OUT.mkdir(exist_ok=True)
CT = "hgca_celltype_v1"

a = ad.read_h5ad(R / "hgca_stroma_3545.h5ad")
a.var_names = a.var["gene_symbol"].astype(str).values
a.var_names_make_unique()
a.raw = None
o = a.obs
o["layer_group"] = np.where(o["radial_tissue_term"].astype(str).str.contains("MUSC"),
                            "with_muscularis", "no_muscularis")

MPF = "Muscularis Propria Fibroblasts"
S1, S2A, S2B, S3 = ("Lamina propria Fibroblasts (S1)", "Crypt Bottom Fibroblasts (S2A)",
                    "Crypt Top Fibroblasts (S2B)", "Submucosal Fibroblasts (S3)")
MYO, SMC, CP = "Myofibroblasts", "Smooth Muscle Cells (SMC)", "Contractile Pericytes"
FIB = [S1, S2A, S2B, S3, MPF, MYO, "Marginal Reticular Cells (MRC)",
       "Fibroblastic Reticular Cells (FRC)", "Mesenchymal Lymphoid Tissue Organizer Cells (mLTo Cells)"]
FIB5 = [S1, S2A, S2B, S3, MPF]
CONTRACTILE = [SMC, MYO, CP]

TOPN_SHEET = 100
summary_rows = []

import re
TECH = [("mitochondrial", r"^MT-"), ("ribosomal", r"^RP[SL]\d"),
        ("heat-shock", r"^(HSPA|HSPB1$|HSPD|HSPE|HSPH|HSP90|DNAJ)"),
        ("stress/immediate-early", r"^(FOS|FOSB|JUN|JUNB|JUND|EGR[1-3]|IER[235]|ZFP36|ATF3|DUSP1|NR4A[1-3]|KLF[246]|BTG2|CEBPD|PPP1R15A|SOCS3|CCN1)$"),
        ("unnamed locus", r"^(A[CLP]\d{6}|FP\d{6}|Z\d{5}|BX\d{6})\.\d+$")]


def tech_flag(gene):
    for name, pat in TECH:
        if re.match(pat, gene):
            return name
    return ""


def de(mask_a, mask_b, name, desc, a_lab, b_lab):
    """Wilcoxon A vs B; both directions in one table (positive logFC = up in A)."""
    sub = a[mask_a | mask_b].copy()
    sub.obs["grp"] = np.where(mask_a[mask_a | mask_b], "A", "B")
    xa, xb = sub[sub.obs.grp == "A"].X, sub[sub.obs.grp == "B"].X
    pa = np.asarray((xa > 0).mean(0)).ravel(); pb = np.asarray((xb > 0).mean(0)).ravel()
    keep = (pa >= 0.05) | (pb >= 0.05)
    sub = sub[:, keep].copy()
    sc.tl.rank_genes_groups(sub, "grp", groups=["A"], reference="B", method="wilcoxon", tie_correct=True)
    df = sc.get.rank_genes_groups_df(sub, "A")
    ma = np.asarray(sub[sub.obs.grp == "A"].X.mean(0)).ravel()
    mb = np.asarray(sub[sub.obs.grp == "B"].X.mean(0)).ravel()
    g = pd.Series(range(sub.n_vars), index=sub.var_names)
    idx = g[df["names"]].values
    df = pd.DataFrame({
        "gene": df["names"].values,
        "log2FC": df["logfoldchanges"].round(3).values,
        "wilcoxon_score": df["scores"].round(2).values,
        "pval_adj": df["pvals_adj"].values,
        "pct_A": (pa[keep][idx] * 100).round(1),
        "pct_B": (pb[keep][idx] * 100).round(1),
        "mean_A": ma[idx].round(3), "mean_B": mb[idx].round(3),
    })
    df["pct_diff"] = (df.pct_A - df.pct_B).round(1)
    df["technical_flag"] = df.gene.map(tech_flag)
    # donor consistency for the strongest genes each way
    sub.obs["donor"] = sub.obs["donor_id"].astype(str)
    cnt = sub.obs.groupby(["donor", "grp"]).size().unstack(fill_value=0)
    donors = cnt[(cnt.get("A", 0) >= 10) & (cnt.get("B", 0) >= 10)].index
    df["donors_tested"] = len(donors)
    df["donor_frac_same_dir"] = np.nan
    if len(donors) >= 3:
        top = pd.concat([df.nlargest(300, "wilcoxon_score"), df.nsmallest(300, "wilcoxon_score")]).gene.unique()
        gi = g[top].values
        sign = np.sign(df.set_index("gene").loc[top, "log2FC"].values)
        agree = np.zeros(len(top))
        for d in donors:
            md = (sub.obs.donor == d).values
            xa_ = np.asarray(sub.X[md & (sub.obs.grp == "A").values][:, gi].mean(0)).ravel()
            xb_ = np.asarray(sub.X[md & (sub.obs.grp == "B").values][:, gi].mean(0)).ravel()
            agree += (np.sign(xa_ - xb_) == sign)
        df.loc[df.gene.isin(top), "donor_frac_same_dir"] = (
            pd.Series(agree / len(donors), index=top).reindex(df.loc[df.gene.isin(top), "gene"]).round(2).values)
    df.to_csv(OUT / f"{name}.tsv", sep="\t", index=False)
    summary_rows.append(dict(table=name, description=desc, group_A=a_lab, group_B=b_lab,
                             n_A=int(mask_a.sum()), n_B=int(mask_b.sum()),
                             donors_with_10_cells_each=len(donors)))
    sig = df[(df.pval_adj < 0.01)]
    up = sig[sig.log2FC > 0].sort_values("wilcoxon_score", ascending=False).head(TOPN_SHEET)
    dn = sig[sig.log2FC < 0].sort_values("wilcoxon_score").head(TOPN_SHEET)
    print(f"{name}: A={mask_a.sum()} B={mask_b.sum()} donors={len(donors)} | up: {', '.join(up.gene[:15])}")
    print(f"{'':>{len(name)}}  down: {', '.join(dn.gene[:15])}")
    return up, dn


lab = o[CT].astype(str).values
is_ = lambda *labs: np.isin(lab, labs)
sheets = {}

# 1. All-vs-all within fibroblast family: each label vs the other fibroblast labels
for L in FIB:
    short = L.split(" (")[0].replace(" ", "_")
    up, _ = de(is_(L), is_(*[x for x in FIB if x != L]), f"1_fib_one_vs_rest__{short}",
               "One fibroblast-family label vs all other fibroblast-family labels", L, "other fibroblast-family labels")
    sheets[f"1 {short[:24]} vs fib"] = up

# 1b. MPF vs every other stromal cell
up, dn = de(is_(MPF), ~is_(MPF), "1b_MPF_vs_all_stroma", "MPF vs all other cells in the Stroma dataset", MPF, "all other stromal cells")
sheets["1b MPF vs all stroma"] = up

# 2. Pairwise MPF vs each sibling (both directions)
for L in [S3, S1, S2A, S2B, MYO, SMC]:
    short = L.split(" (")[-1].rstrip(")") if "(" in L else L.split()[0]
    up, dn = de(is_(MPF), is_(L), f"2_MPF_vs_{short}", f"MPF vs {L}, pairwise", MPF, L)
    sheets[f"2 MPF up vs {short}"] = up
    sheets[f"2 {short} up vs MPF"] = dn

# 3. Contractile vs non-contractile
up, dn = de(is_(*CONTRACTILE), is_(*FIB5), "3a_contractile_vs_noncontractile_fib",
            "Contractile (SMC, myofibroblasts, contractile pericytes) vs non-contractile fibroblasts (S1, S2A, S2B, S3, MPF)",
            "SMC + Myofibroblasts + Contractile Pericytes", "S1 + S2A + S2B + S3 + MPF")
sheets["3a contractile up"] = up; sheets["3a noncontractile up"] = dn
up, dn = de(is_(MPF), is_(S1, S2A, S2B, S3), "3b_MPF_vs_other_noncontractile_fib",
            "MPF vs the other non-contractile fibroblasts (S1, S2A, S2B, S3)", MPF, "S1 + S2A + S2B + S3")
sheets["3b MPF vs S1-S3 up"] = up

# 4. By study: the MPF signature is not equally strong in every study
KONG = "Kong2023_v2"
study = o["dataset_id"].astype(str).values
sig_genes = ["KCNN3", "P2RY1", "CA8", "PLCB4", "THBS4", "RAMP1", "GUCY1A1", "SCN7A", "C7", "DPT", "PDGFRA",
             "CFD", "SCARA5", "PI16", "SFRP1", "MFAP5", "CD34", "FOS", "EGR1"]
gi_sig = [int(np.where(a.var_names == g)[0][0]) for g in sig_genes]
sig_rows = []
for L in [MPF, S3]:
    for st in o.loc[o[CT] == MPF, "dataset_id"].astype(str).value_counts().index:
        m = (lab == L) & (study == st)
        if m.sum() < 20:
            continue
        x = a.X[np.where(m)[0]][:, gi_sig]
        pct = np.asarray((x > 0).mean(0)).ravel() * 100
        meta = o[m]
        sig_rows.append(dict(label=L, study=st, cells=int(m.sum()), donors=meta.donor_id.nunique(),
                             collection=", ".join(sorted(meta.sample_collection_method.astype(str).unique())),
                             radial_layer=", ".join(sorted(meta.radial_tissue_term.astype(str).unique())),
                             tissue=", ".join(sorted(meta.tissue.astype(str).unique())),
                             **{g: round(v) for g, v in zip(sig_genes, pct)}))
sig = pd.DataFrame(sig_rows)
sig.to_csv(OUT / "4a_signature_by_study.tsv", sep="\t", index=False)
kong = study == KONG
up, dn = de(is_(MPF) & kong, is_(MPF) & ~kong, "4b_MPF_Kong2023v2_vs_MPF_other_studies",
            "MPF from Kong2023_v2 (ileal biopsies) vs MPF from all other studies",
            "MPF, Kong2023_v2", "MPF, other studies")
sheets["4b MPF Kong up vs other MPF"] = up; sheets["4b other MPF up vs Kong MPF"] = dn
up, dn = de(is_(MPF) & ~kong, is_(S3) & ~kong, "4c_MPF_vs_S3_without_Kong2023v2",
            "MPF vs S3, leaving out Kong2023_v2", "MPF (not Kong2023_v2)", "S3 (not Kong2023_v2)")
sheets["4c MPF up vs S3, no Kong"] = up; sheets["4c S3 up vs MPF, no Kong"] = dn
up, dn = de(is_(MPF) & kong, is_(S3) & kong, "4d_MPF_vs_S3_within_Kong2023v2",
            "MPF vs S3, Kong2023_v2 only", "MPF (Kong2023_v2)", "S3 (Kong2023_v2)")
sheets["4d MPF up vs S3, Kong only"] = up; sheets["4d S3 up vs MPF, Kong only"] = dn

# 5. Composition / context tables
comp = {}
for c in ["dataset_id", "sample_collection_method", "radial_tissue_term", "tissue", "disease"]:
    t = pd.crosstab(o[c].astype(str), o[CT].astype(str))[FIB5 + [MYO, SMC]]
    comp[c] = t
    t.to_csv(OUT / f"5_composition_by_{c}.tsv", sep="\t")
ctx = (o[o[CT] == MPF].groupby(["dataset_id", "sample_collection_method", "radial_tissue_term", "tissue"], observed=True)
       .agg(cells=("donor_id", "size"), donors=("donor_id", "nunique")).reset_index().sort_values("cells", ascending=False))
ctx.to_csv(OUT / "5_MPF_context.tsv", sep="\t", index=False)

# 6. Gene panel: % expressing and mean, per label
panel = sys.argv[2].split(",") if len(sys.argv) > 2 else []
panel = [g for g in dict.fromkeys(panel) if g in a.var_names]
labs = FIB + [SMC, CP, "Interstitial Cells of Cajal (ICC)", "Glia"]
rows = []
for L in labs:
    x = a[lab == L][:, panel].X
    pct = np.asarray((x > 0).mean(0)).ravel() * 100
    mean = np.asarray(x.mean(0)).ravel()
    rows.append(pd.Series(dict(zip(panel, [f"{p:.0f}% ({m:.2f})" for p, m in zip(pct, mean)])), name=L))
pan = pd.DataFrame(rows).T
pan.index.name = "gene"
pan.to_csv(OUT / "6_gene_panel.tsv", sep="\t")

# workbook
S = pd.DataFrame(summary_rows)
with pd.ExcelWriter(OUT / "HGCA_stroma_MPF_DEGs.xlsx") as w:
    S.to_excel(w, sheet_name="comparisons", index=False)
    sig.to_excel(w, sheet_name="4a signature by study", index=False)
    ctx.to_excel(w, sheet_name="5 MPF sampling context", index=False)
    comp["dataset_id"].to_excel(w, sheet_name="5 cells by study")
    comp["radial_tissue_term"].to_excel(w, sheet_name="5 cells by radial layer")
    comp["sample_collection_method"].to_excel(w, sheet_name="5 cells by collection")
    pan.to_excel(w, sheet_name="6 gene panel")
    for k, v in sheets.items():
        v.to_excel(w, sheet_name=k[:31], index=False)
S.to_csv(OUT / "comparisons.tsv", sep="\t", index=False)
print("done")
