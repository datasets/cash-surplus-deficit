#!/usr/bin/env python3
"""Rebuild data/cash-surp-def.csv from the World Bank's WDI Database Archives.

The World Bank withdrew this indicator (GC.BAL.CASH.GD.ZS) at the end of 2016. The file it still offers for
download holds values that cannot be shares of GDP (-371 for the US in 2009), so this reads the October 2016
release instead, the last one with usable values. Standard library only.
"""
import csv
import json
import os
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "data", "cash-surp-def.csv")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = ("https://api.worldbank.org/v2/sources/57/country/all/series/GC.BAL.CASH.GD.ZS"
       "/version/201610/time/all?format=json&per_page=8000&page={}")
DROP = {("SMR", "1995")}  # 3,333% of GDP: an error in the source


def fetch():
    page, pages, rows = 1, 1, []
    while page <= pages:
        req = urllib.request.Request(URL.format(page), headers={"User-Agent": UA})
        doc = json.load(urllib.request.urlopen(req, timeout=60))
        pages = doc["pages"]
        for item in doc["source"]["data"]:
            if item["value"] is None:
                continue
            var = {v["concept"]: v for v in item["variable"]}
            code, year = var["Country"]["id"], var["Time"]["value"]
            if (code, year) not in DROP:
                rows.append((var["Country"]["value"].strip(), code, year, item["value"]))
        page += 1
    return sorted(rows)


def main():
    rows = fetch()
    if len(rows) < 3500:
        raise SystemExit(f"only {len(rows)} values: the archive's answer looks incomplete, nothing written")
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Country Name", "Country Code", "Year", "Value"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {len({r[1] for r in rows})} countries and groups")


if __name__ == "__main__":
    main()
