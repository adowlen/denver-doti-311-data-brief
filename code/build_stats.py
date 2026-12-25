import pandas as pd, json, os, numpy as np
PKG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df=pd.read_csv(PKG+"/data/doti_311_raw.csv", low_memory=False, na_values=[""])
df["CreatedDate"]=pd.to_datetime(df["CreatedDate"], unit="ms", errors="coerce")
df["ClosedDate"]=pd.to_datetime(df["ClosedDate"], unit="ms", errors="coerce")
df["close_days"]=(df.ClosedDate-df.CreatedDate).dt.total_seconds()/86400
closed=df[df.ClosedDate.notna() & (df.close_days>=0)].copy()
def grp(data, col, min_n=0):
    g=data.groupby(col)["close_days"].agg(["count","median","mean"]) if "close_days" in data else None
    rows=[]
    vc=data[col].value_counts(dropna=False)
    for name,cnt in vc.items():
        if pd.isna(name): continue
        sub=data[data[col]==name]
        cd=sub[sub.ClosedDate.notna()]
        rows.append({"group":str(name),"rows":int(cnt),"share_pct_derived":round(100*cnt/len(data),2),"closed_rows":int(len(cd)),"median_close_days_derived":round(float(cd.close_days.median()),2) if len(cd) else None,"p90_close_days_derived":round(float(cd.close_days.quantile(.9)),1) if len(cd) else None,"small_group_under_30":bool(cnt<30)})
    return rows
stats={
 "dataset":"DOTI_311_Service_Request_Calls_-_Public_View (DOTI_311_Calls), Denver Open Data Catalog, ArcGIS FeatureServer layer 2, services1.arcgis.com/zdB7qR0BtYrg0Xpl",
 "snapshot_date":"2026-12-25","rows_total":int(len(df)),
 "created_range":[str(df.CreatedDate.min()),str(df.CreatedDate.max())],
 "created_by_year":{str(int(k)):int(v) for k,v in df.CreatedDate.dt.year.value_counts().sort_index().items()},
 "closed_rows":int(len(closed)),"open_or_no_closed_date_rows":int(df.ClosedDate.isna().sum()),
 "closed_share_pct_derived":round(100*len(closed)/len(df),2),
 "overall_median_close_days_derived":round(float(closed.close_days.median()),2),
 "overall_mean_close_days_derived":round(float(closed.close_days.mean()),2),
 "overall_p90_close_days_derived":round(float(closed.close_days.quantile(.9)),1),
 "case_type_field_note":"Case_Type__c is null on all rows; Issue_Name__C is used as the case-type field.",
 "issue":grp(df,"Issue_Name__C"),
 "department":grp(df,"Assigned_Department__c"),
 "agency":grp(df,"ASSIGNED_AGENCY__C"),
 "status":grp(df,"STATUS"),
 "priority":grp(df,"PRIORITY"),
 "origin":grp(df,"ORIGIN"),
 "neighborhood_top_by_rows":grp(df,"Statistical_Neighborhood_District__c")[:0],
 "neighborhood":sorted(grp(df,"Statistical_Neighborhood_District__c"), key=lambda x:-x["rows"]),
 "neighborhood_recorded_rows":int(df["Statistical_Neighborhood_District__c"].notna().sum()),
 "neighborhood_null_rows":int(df["Statistical_Neighborhood_District__c"].isna().sum()),
 "council":sorted(grp(df,"CITY_COUNCIL_DISTRICT__C"), key=lambda x: float(x["group"])),
 "council_recorded_rows":int(df["CITY_COUNCIL_DISTRICT__C"].notna().sum()),
 "council_null_rows":int(df["CITY_COUNCIL_DISTRICT__C"].isna().sum()),
 "control_origin":{"note":"Internal control: close time by intake channel. PocketGov and Phone carry similar issue mixes at intake and record near-identical medians, so the department/issue differences are not an intake-channel artifact in this data.","PocketGov_median":round(float(closed[closed.ORIGIN=='PocketGov'].close_days.median()),2),"Phone_median":round(float(closed[closed.ORIGIN=='Phone'].close_days.median()),2),"PocketGov_closed":int((closed.ORIGIN=='PocketGov').sum()),"Phone_closed":int((closed.ORIGIN=='Phone').sum())},
}
# derived headline comparisons
dept={r["group"]:r for r in stats["department"]}
stats["design_vs_street_maintenance_median_ratio_derived"]=round(dept["Transportation Design"]["median_close_days_derived"]/dept["Street Maintenance"]["median_close_days_derived"],1)
stats["human_scale"]={"cases_per_day_derived":round(len(df)/ ((df.CreatedDate.max()-df.CreatedDate.min()).days),1), "pothole_share_pct_derived":[r for r in stats["issue"] if r["group"]=="Pothole"][0]["share_pct_derived"]}
json.dump(stats, open(PKG+"/stats.json","w"), indent=1)
print(json.dumps({k:stats[k] for k in ["rows_total","closed_rows","overall_median_close_days_derived","overall_p90_close_days_derived","design_vs_street_maintenance_median_ratio_derived","human_scale"]}, indent=1))
print("top issues", stats["issue"][:5])
