The average person in China now has 131 grams of protein a day in their food supply, more than the 124 grams in the United States. In 1961, at the end of a famine, China had 39. This dataset gives the calories, protein and fat available per person per day in 187 countries and territories since 1961, from the UN Food and Agriculture Organization (FAO), with the calories that come from each food group.

This is food available, not food eaten: what households and restaurants throw away is still counted.

## What stands out

- **China passed the United States on protein in 2021 and has stayed ahead.** Most of China's comes from plants: 53 of its 131 grams are from meat, fish, eggs and milk, against 84 of 124 in the US.
- **China went from second lowest of 153 countries to level with the UK on calories.** It had 1,400 a day per person in 1961, when only Burkina Faso had less. It has 3,500 now, against 3,470 in the UK and 2,720 in India.
- **War shows up as missing food.** Syria fell from 3,080 calories a day in 2010 to 2,210 in 2024, the largest drop of any country. Yemen fell from 2,100 to 1,700, the lowest in the world.
- **The world now gets far more calories from vegetable oil than from meat**: 320 a day per person against 210. In 1961 the two were level at 110.

## Data

- `food-supply.csv`: calories, protein, fat and animal protein per person per day, one row per area, series and year.
- `calories-by-food-group.csv`: the same calories split into 21 food groups, from cereals and sugar to meat and milk, with plant and animal totals.

The `area_type` column separates countries and former countries from regions (the world, continents and other groups).

## Caveats

- **FAO changed its method and population figures in 2010.** `historic` runs from 1961 to 2013 and `current` from 2010. They overlap for four years and should not be joined. World calories differ by about 1%, Serbia's by 25%. The new method raised China's protein by about 14% and the US's by 7%, so China's lead depends partly on it.
- **China** here means mainland China. FAO's China total, which adds Hong Kong, Macao and Taiwan, is marked as a `region` so nobody is counted twice.
- **These are estimates**, built from production, trade and stocks. A gap of a few per cent, such as China and the UK on calories, is too small to rank on.
- **Not every country covers every year.** Syria starts in 2010 and North Korea stops in 2018. The USSR, Yugoslavia and other former countries stop when they split up.

## Source and licence

FAO. 2026. FAOSTAT: [Food Balances (2010-)](https://www.fao.org/faostat/en/#data/FBS) and [Food Balances (-2013, old methodology and population)](https://www.fao.org/faostat/en/#data/FBSH). Accessed on 22 December 2026. Licence: CC-BY-4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en) add that the data must not be used to promote a company or product, or to suggest FAO's endorsement. DataHub reshaped the tables and added ISO country codes; the values are FAO's.

## Upkeep

Updated annually. FAO last updated the current series on 21 December 2026, with figures to 2024. A job checks every month and publishes new figures if the data check passes.
