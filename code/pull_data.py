import requests, csv, json, os, collections, statistics
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE="https://services1.arcgis.com/zdB7qR0BtYrg0Xpl/ArcGIS/rest/services/DOTI_311_Service_Request_Calls_-_Public_View/FeatureServer/2"
s=requests.Session()
meta=s.get(BASE, params={"f":"json"}, timeout=60).json()
fields=[f["name"] for f in meta["fields"]]
count=s.get(BASE+"/query", params={"where":"1=1","returnCountOnly":"true","f":"json"}, timeout=60).json()["count"]
rows=[]; offset=0
while True:
    r=s.get(BASE+"/query", params={"where":"1=1","outFields":"*","returnGeometry":"true","outSR":"4326","orderByFields":"OBJECTID ASC","resultOffset":offset,"resultRecordCount":2000,"f":"json"}, timeout=120); r.raise_for_status()
    feats=r.json().get("features",[])
    for f in feats:
        a=dict(f["attributes"]); g=f.get("geometry") or {}; a["geo_lon"]=g.get("x"); a["geo_lat"]=g.get("y"); rows.append(a)
    offset+=len(feats)
    if not feats or offset>=count: break
print("rows",len(rows),count)
cols=fields+["geo_lon","geo_lat"]
with open(PKG+"/data/doti_311_raw.csv","w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh, fieldnames=cols); w.writeheader()
    for row in rows: w.writerow({k:row.get(k) for k in cols})
json.dump({"service":BASE,"dataset":"DOTI_311_Service_Request_Calls_-_Public_View, Denver Open Data Catalog","server_count":count,"pulled_rows":len(rows),"pulled_at":"2026-12-25","editingInfo_dataLastEditDate_epoch_ms":meta.get("editingInfo",{}).get("dataLastEditDate"),"fields":cols}, open(PKG+"/data/pull_log.json","w"), indent=1)
