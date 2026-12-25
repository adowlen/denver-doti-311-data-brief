import json, os, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
PKG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open(PKG+"/stats.json"))
plt.rcParams.update({"font.size":9,"axes.edgecolor":"#444444","axes.labelcolor":"#222222","text.color":"#222222","xtick.color":"#333333","ytick.color":"#333333"})
AMBER="#D98E00"; TEAL="#0F766E"; CHAR="#2B2B2B"
def barh(rows, key, xlabel, fname, color, note):
    rows=rows[::-1]
    fig,ax=plt.subplots(figsize=(7.2, max(2.8, .48*len(rows)+1.2)))
    ax.barh([r["group"] for r in rows],[r[key] for r in rows], color=color)
    for i,r in enumerate(rows): ax.text(r[key], i, f"  {r[key]:,}", va="center", fontsize=8)
    ax.set_xlabel(xlabel); ax.spines[["top","right"]].set_visible(False)
    fig.text(.01,.01,note, fontsize=7, color="#555555", ha="left", wrap=True)
    fig.tight_layout(rect=[0,.06,1,1]); fig.savefig(PKG+"/charts/"+fname, dpi=200); plt.close(fig)
issues=sorted(S["issue"], key=lambda x:-x["rows"])[:10]
barh(issues,"rows","Cases (all 29,956 records, by Issue_Name__C as recorded)","chart_issue_counts.png",TEAL,"Case_Type__c is blank on all records; Issue_Name__C is the case-type field used. Source: DOTI 311 public view, pulled 2026-12-25.")
med=sorted([r for r in S["issue"] if r["closed_rows"]>=80], key=lambda x:-x["median_close_days_derived"])[:10]
barh(med,"median_close_days_derived","Median days to close (closed cases only)","chart_issue_median_days.png",AMBER,"Medians are derived from CreatedDate to ClosedDate. Only issues with at least 80 closed cases are shown. Source: DOTI 311 public view, pulled 2026-12-25.")
dept=sorted([r for r in S["department"] if r["rows"]>=300], key=lambda x:-x["median_close_days_derived"])
barh(dept,"median_close_days_derived","Median days to close (closed cases only), departments with 300+ cases","chart_department_median_days.png",CHAR,"Medians are derived from CreatedDate to ClosedDate. Source: DOTI 311 public view, pulled 2026-12-25.")
council=S["council"]
fig,ax=plt.subplots(figsize=(7.2,3.6))
ax.bar([r["group"] for r in council],[r["median_close_days_derived"] for r in council], color=TEAL)
for i,r in enumerate(council): ax.text(i, r["median_close_days_derived"]+.15, f"{r['median_close_days_derived']:.1f}", ha="center", fontsize=8)
ax.set_ylabel("Median days to close"); ax.set_xlabel("City Council district (as recorded; 1,346 records carry no district and are excluded)")
ax.spines[["top","right"]].set_visible(False); fig.tight_layout(); fig.savefig(PKG+"/charts/chart_council_median_days.png", dpi=200); plt.close(fig)
print("charts done")
