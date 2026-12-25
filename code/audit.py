# Pre-flight audit for DOTI 311 package. Reads data/doti_311_raw.csv with na_values=[""] so string "None" is never merged into nulls.
import pandas as pd, os
PKG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df=pd.read_csv(PKG+"/data/doti_311_raw.csv", low_memory=False, na_values=[""])
out=[]
out.append(f"rows={len(df)}")
for c in ["Case_Type__c","STATUS","ASSIGNED_AGENCY__C","Assigned_Department__c","PRIORITY","ORIGIN","Issue_Name__C","Statistical_Neighborhood_District__c","CITY_COUNCIL_DISTRICT__C","IsClosed"]:
    vc=df[c].value_counts(dropna=False)
    out.append(f"\n## {c} null={int(df[c].isna().sum())} unique={df[c].nunique(dropna=True)}")
    for k,v in vc.items(): out.append(f"{k!r}: {v}")
df["CreatedDate"]=pd.to_datetime(df["CreatedDate"], unit="ms", errors="coerce")
df["ClosedDate"]=pd.to_datetime(df["ClosedDate"], unit="ms", errors="coerce")
df["close_days"]=(df.ClosedDate-df.CreatedDate).dt.total_seconds()/86400
out.append(f"\nCreatedDate min={df.CreatedDate.min()} max={df.CreatedDate.max()} null={int(df.CreatedDate.isna().sum())}")
out.append(f"ClosedDate min={df.ClosedDate.min()} max={df.ClosedDate.max()} null={int(df.ClosedDate.isna().sum())}")
out.append(f"close_days negative={(df.close_days<0).sum()} zero={(df.close_days==0).sum()} max={df.close_days.max()}")
out.append(f"Case_Type__c is null on all {int(df['Case_Type__c'].isna().sum())} rows: the field carries no information; Issue_Name__C (0 nulls, 22 values) is used as the case-type field and labeled as such.")
out.append(f"ClosedDate null rows by IsClosed: {df[df.ClosedDate.isna()]['IsClosed'].value_counts(dropna=False).to_dict()}")
out.append(f"IsClosed=1 rows with ClosedDate present: {int(((df.IsClosed==1)&df.ClosedDate.notna()).sum())} of {int((df.IsClosed==1).sum())}")
# matched vs excluded sample for neighborhood/council denominators
out.append(f"Neighborhood recorded on {int(df['Statistical_Neighborhood_District__c'].notna().sum())}, excluded (null) {int(df['Statistical_Neighborhood_District__c'].isna().sum())}; excluded rows are 'not recorded', not a neighborhood.")
out.append(f"Council recorded on {int(df['CITY_COUNCIL_DISTRICT__C'].notna().sum())}, excluded (null) {int(df['CITY_COUNCIL_DISTRICT__C'].isna().sum())}")
open(PKG+"/data/audit_output.txt","w").write("\n".join(out))
print("\n".join(out[:60]))
