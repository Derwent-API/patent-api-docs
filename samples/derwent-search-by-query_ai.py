import json
import ast
import requests
import Config
import pandas as pd

PassWord = "YourKey"
QueryStr = Config.AI_IPAPI
OffsetQuery = 0
SizeQuery = 200
Collections = Config.COLLECTIONS
DataType = "fld_dwpi"

url = "https://api.clarivate.com/patents/derwent/search-by-query"
headers = {
    "X-ApiKey": PassWord,
    "Content-Type": "application/json"
}

query = {
    "params": [
        {
            "query": QueryStr,
            "collections": Collections,
            "offset": OffsetQuery,
            "size": SizeQuery,
            "search-on-datatype": DataType,
            "return-listref": "True",
            "search-limit": "200",
            "display-limit": "200",
            "return-fields": "pn,pd,pa,tid,-rank,snippet,pan,cuppa,copa,pa",
            "summarization-filter":{"cc":"US|JP|KR|DE","prd":"20200101"}
             }
    ]
}

required_cols = [
    "id","pn:docdb","pan","rank","pn","cc","cuppa","copa",
    "pa","ad","pd","tid"
]

print(query["params"])
response = requests.post(url, headers=headers, json=query)
print(response.status_code)
print(json.dumps(response.json(), indent=4, sort_keys=True))
parsed = response.json()
print(f"Query response Code: {response.status_code}")
listref = parsed["header"]["listref"]
FOUND = parsed["header"]["found"]
print(f"Listref: {listref}\nFOUND: {int(FOUND):,}")

bodyDocuments = parsed['body']

flattened = []
for entry in bodyDocuments:
    flat_entry = {'id': entry['id'], 'rank': entry['rank']}
    for field in entry['field']:
        flat_entry[field.get('name')] = field.get('value')
    flattened.append(flat_entry)

dfSearch = pd.DataFrame(flattened)

# --- CORRECT COLUMN ORDER ---
new_order = (
    ["rank", "id","pa"] +
    [c for c in dfSearch.columns if c not in ["rank", "id","pa"]]
)
dfSearch = dfSearch[new_order]

# --- SAFE RANK CONVERSION ---
dfSearch["rank"] = pd.to_numeric(dfSearch["rank"], errors="coerce")
dfSearch["rank"] = (dfSearch["rank"] * 100).round().astype("Int64")
dfSearch["snippet"] = dfSearch["snippet"].apply(ast.literal_eval)
dfSearch["snippet"] = dfSearch["snippet"].apply(lambda d: f"{d.get('src').title()}: {d.get('text')}")
print(dfSearch["snippet"])

dfSearch.to_csv("AI_results.csv", index=False)