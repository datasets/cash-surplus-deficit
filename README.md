Kuwait's government ran a deficit twice the size of the country's whole economy in 1991. In 2009 the US and UK passed 11% of GDP, the deepest for both since the figures begin in 1972. This is the World Bank's central government cash surplus or deficit as a share of GDP, for about 150 countries and 30 country groups, 1972 to 2014.

**The values changed on 26 December 2026.** Until then this dataset held the file the World Bank still offers for download, whose values cannot be shares of GDP (it shows the US at −371 for 2009). The data now comes from the World Bank's November 2016 release, the last with usable values, where the US figure for 2009 is −11.8. If you downloaded the file before that date, please replace it.

## Data

`data/cash-surp-def.csv`: one row per country (or group) and year.

- `Country Name`, `Country Code`: World Bank name and three-letter code. Groups such as the euro area, the world and low-income countries are included; leave them out before adding or averaging countries.
- `Year`: 1972 to 2014. Most countries start in 1990 or later, and 44 have a figure for 2014.
- `Value`: cash surplus (positive) or deficit (negative), % of GDP.

## Before you use it

- **Central government only**, so spending and borrowing by states, regions and towns are left out. For federal countries such as Germany the total public balance can be quite different. Some countries report only the central budget, without social security.
- **Some extreme values are real one-offs**: Kuwait's −204% in 1991 (the Gulf War), Ireland's −32% in 2010 (bank rescues). One was plainly an error in the source, San Marino's 3,333% for 1995, and is left out.
- **The series ended.** The World Bank withdrew it in December 2016. For current figures use general government net lending or borrowing in [IMF World Economic Outlook](https://datahub.io/core/imf-world-economic-outlook).

## Source and licence

World Bank, World Development Indicators, indicator GC.BAL.CASH.GD.ZS (from the IMF's Government Finance Statistics), November 2016 release, read from the [WDI Database Archives](https://databank.worldbank.org/source/wdi-database-archives). Licence: [Creative Commons Attribution 4.0](https://datacatalog.worldbank.org/public-licenses). The files in `archive/` are the earlier, unusable downloads, kept as history.

`python scripts/process.py` rebuilds the file.
