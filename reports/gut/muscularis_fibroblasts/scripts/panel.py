import sys, numpy as np, pandas as pd, anndata as ad
from pathlib import Path
R=Path(sys.argv[1]); OUT=R/"degs"; CT="hgca_celltype_v1"
groups=[("HGCA author markers","DPT,C7,KCNN3,CA8,PLCB4,PDGFRA"),
 ("Literature: muscularis PDGFRA+ (SIP) cells","PDGFRA,KCNN3,P2RY1,ADORA1,ART4,CD34,PDGFRB,KCNJ8,ABCC9"),
 ("Literature: serosal/subserosal","CACNA1G,WT1,UPK3B,MSLN,KRT19"),
 ("Literature: S3 / deep (contrast)","C7,CCDC80,GREM1,SHISA3,FIBIN,C1QTNF3,OGN,SMAD7,THBS2,MGP"),
 ("Literature: S1 mucosal (contrast)","ADAMDEC1,DCN,SLIT2,CXCL12"),
 ("ICC (should be absent)","KIT,ANO1"),
 ("Contractile","ACTA2,DES,MYH11,CNN1,TAGLN,ACTG2,MYOCD"),
 ("Top MPF genes from this DE","THBS4,SCN7A,RAMP1,GUCY1A1,SNCA,PDGFRL,TAC1,CHODL,NRK,CNGA3")]
a=ad.read_h5ad(R/"hgca_stroma_3545.h5ad"); a.var_names=a.var.gene_symbol.astype(str).values; a.var_names_make_unique()
lab=a.obs[CT].astype(str).values
labs=["Lamina propria Fibroblasts (S1)","Crypt Bottom Fibroblasts (S2A)","Crypt Top Fibroblasts (S2B)","Submucosal Fibroblasts (S3)","Muscularis Propria Fibroblasts","Myofibroblasts","Smooth Muscle Cells (SMC)","Contractile Pericytes","Interstitial Cells of Cajal (ICC)","Glia","Marginal Reticular Cells (MRC)","Fibroblastic Reticular Cells (FRC)","Mesenchymal Lymphoid Tissue Organizer Cells (mLTo Cells)","Adipocytes"]
rows=[]
for grp,gs in groups:
  for g in gs.split(","):
    if g not in a.var_names: rows.append({"group":grp,"gene":g,"note":"not in dataset"}); continue
    r={"group":grp,"gene":g}
    for L in labs:
      x=a[lab==L][:,g].X; r[L]=f"{(x>0).mean()*100:.0f}% ({x.mean():.2f})"
    rows.append(r)
df=pd.DataFrame(rows); df.to_csv(OUT/"6_gene_panel.tsv",sep="\t",index=False)
with pd.ExcelWriter(OUT/"HGCA_stroma_MPF_DEGs.xlsx",mode="a",if_sheet_exists="replace",engine="openpyxl") as w:
  df.to_excel(w,sheet_name="6 gene panel",index=False)
print(df[["group","gene"]+labs[:6]].to_string())
