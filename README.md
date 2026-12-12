<a className="gh-badge" href="https://datahub.io/core/cash-surplus-deficit"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

The World Bank's archived series of central government cash surplus or deficit, labelled as a percentage of GDP, by country, 1972 to 2014.

**Do not use these values as shares of GDP.** Most of them cannot be: half of all countries' 1990 figures exceed 28% of GDP either way, and the United States shows −371 for 2009, when its federal deficit was about 10% of GDP. This is how the World Bank's own archived file reads (indicator GC.BAL.CASH.GD.ZS, moved to its WDI Database Archives), so the error is in the source, not the copy. The series no longer updates. For budget balances use general government net lending or borrowing (% of GDP) in [IMF World Economic Outlook](https://datahub.io/core/imf-world-economic-outlook).

## Data

`data/cash-surp-def.csv`: one row per country and year, with `Country Name`, `Country Code`, `Year` and `Value` as published by the World Bank.

## Preparation

`python scripts/process.py` downloads the archived World Bank file and rebuilds the CSV.

## License

All data is licensed under the Open Data Commons Public Domain Dedication and License. All code is licensed under the MIT/BSD license.

Note that while no credit is formally required a link back or credit to Rufus Pollock and the Open Knowledge Foundation is much appreciated.
