import json
import sys
import requests
import Config
import pandas as pd

DEFAULT_FIELDS = "cm,pa,py"
DEFAULT_SIZES = "5,5,5"
SUGGESTED = "pa, cm, ic, mc, cpc, prye, py, cc, dc,cg,copa,cuppa,prce"


def ask_snapshot():
    """Ask for snapshot fields and sizes, e.g. 'cm,pa 3,3'. Enter = defaults."""
    print(f"Suggested fields: {SUGGESTED}")
    print("Up to 3 fields (outer level first), then a count per level. Example: cm,pa 3,3")
    while True:
        text = input(f"Fields and counts [Enter = {DEFAULT_FIELDS} {DEFAULT_SIZES}]: ").strip()
        if not text:
            return DEFAULT_FIELDS, DEFAULT_SIZES
        parts = text.split()
        if len(parts) != 2:
            print("  Use the format: fields counts   (example: cm,pa 3,3)")
            continue
        fields = [f.strip().lower() for f in parts[0].split(",") if f.strip()]
        sizes = [s.strip() for s in parts[1].split(",") if s.strip()]
        if not 1 <= len(fields) <= 3:
            print("  Choose 1 to 3 fields.")
        elif len(set(fields)) != len(fields):
            print("  Each field can only be used once.")
        elif len(fields) != len(sizes):
            print(f"  {len(fields)} field(s) but {len(sizes)} count(s); they must match.")
        elif not all(s.isdigit() and int(s) > 0 for s in sizes):
            print("  Counts must be positive whole numbers.")
        else:
            return ",".join(fields), ",".join(sizes)


SNAPSHOT_FIELDS, SNAPSHOT_SIZE = ask_snapshot()
print(f"Using snapshot fields: {SNAPSHOT_FIELDS}  sizes: {SNAPSHOT_SIZE}")

QueryStr = "((ck=minn-c) and (upb>=2026074))"
url = "https://api.clarivate.com/patents/derwent/search-by-query"
headers = {
    "X-ApiKey": Config.USERKEY,
    "Content-Type": "application/json"
}

query = {
  "params": [
    {
      "query":QueryStr,
      "collections": Config.COLLECTIONS,
      "offset": "0",
      "size": "1",
      "search-on-datatype": "fld_dwpi",
      "return-listref": "true",
       "return-body": "true",
      "return-documents": "false",
      "search-limit": "1000000",
      "display-limit": "1000000",
      "snapshot":SNAPSHOT_FIELDS,
       "snapshotSize":SNAPSHOT_SIZE,
       "snapshot-return-documents":"false",
      "return-fields": "id"
    }
  ]
}

print(query["params"])
response = requests.post(url, headers=headers, json=query)
print(response.status_code)
print(json.dumps(response.json(), indent=4, sort_keys=True))
snapshot_json = response.json()
print(f"Query response Code: {response.status_code}")
listref = snapshot_json["header"]["listref"]
FOUND = snapshot_json["header"]["found"]
print(f"Listref: {listref}\nFOUND: {int(FOUND):,}")

def flatten_snapshot(snapshot_json):
    records = snapshot_json["snapshot"]["record"][0]
    rows = []

    def extract_elements(parent_dict, element_list):
        if not isinstance(element_list, list):
            return
        for el in element_list:
            row = parent_dict.copy()
            row["element_value"] = el.get("value")
            row["element_count"] = int(el.get("count", 0))
            rows.append(row)

    # LEVEL 1: element only
    if "element" in records:
        extract_elements({}, records["element"])
        return pd.DataFrame(rows)

    # LEVEL 2: row → element
    if "row" in records:
        for r in records["row"]:
            row_base = {
                "row_value": r.get("value"),
                "row_count": int(r.get("count", 0)),
            }
            extract_elements(row_base, r.get("element", []))
        return pd.DataFrame(rows)

    # LEVEL 3: sheet → row → element
    if "sheet" in records:
        for s in records["sheet"]:

            # skip sheets with no rows
            if "row" not in s:
                continue

            sheet_base = {
                "sheet_value": s.get("value"),
                "sheet_count": int(s.get("count", 0)),
            }

            for r in s["row"]:
                row_base = sheet_base.copy()
                row_base.update({
                    "row_value": r.get("value"),
                    "row_count": int(r.get("count", 0)),
                })

                extract_elements(row_base, r.get("element", []))

        return pd.DataFrame(rows)

    raise ValueError("Unknown JSON structure")

df = flatten_snapshot(snapshot_json)

#df = df.sort_values(by=["row_value"], ascending=False)

df.to_csv("snapshot_output.csv", index=False)
print(df)
