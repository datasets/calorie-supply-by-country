# Provenance

Downloaded on 22 December 2026 from FAO's FAOSTAT bulk download server. FAO's catalogue (https://bulks-faostat.fao.org/production/datasets_E.json) gives the last data update as 21 December 2026 for Food Balances (2010-) and 10 March 2023 for Food Balances (-2013, old methodology and population).

The two zips feed the build. They are not in git (53 MB together); the build downloads them again.

| File | URL | Bytes | SHA-256 | In git |
|---|---|---|---|---|
| FoodBalanceSheets_E_All_Data.zip | https://bulks-faostat.fao.org/production/FoodBalanceSheets_E_All_Data.zip | 24063666 | ec843c5963aecec9739e965ba4a55baebe300f45a0978cb5f86ccfadb6d24880 | no |
| FoodBalanceSheetsHistoric_E_All_Data.zip | https://bulks-faostat.fao.org/production/FoodBalanceSheetsHistoric_E_All_Data.zip | 28903536 | 659f97091f8df8d74ae8fc1f8747100093ff5f2775dbcc483814598b31cf83f9 | no |

The build reads the `_NOFLAG.csv` member of each: elements 664 (kcal per person per day), 674 (protein, g) and 684 (fat, g); item 2901 (grand total) and the food group items.

## Country codes

`scripts/m49-iso3.csv` maps UN M49 codes, which FAO gives for every area, to ISO 3166-1 alpha-3 codes. It comes from the UN Statistics Division's M49 table (https://unstats.un.org/unsd/methodology/m49/overview/, retrieved 22 December 2026). That table has no entry for Taiwan (M49 158 in FAO's files); TWN was added by hand from ISO 3166-1.

## Terms

FAO Statistical Database Terms of Use (https://www.fao.org/contact-us/terms/db-terms-of-use/en, read 22 December 2026): "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0) available here as complemented by the Terms of Use outlined below."

The additional terms: "Datasets shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s), and/or in any way that suggests that FAO endorses any specific company, products or services." Data must not be used "in a manner that falsifies or misrepresents their content". Attribution format: "FAO. [YYYY (year of last update)]. [Name of database: Name of dataset OR Name of database]. [Accessed on [DD Month YYYY]]. [URL] Licence: CC-BY-4.0."
