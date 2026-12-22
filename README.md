China has caught up with the United States on protein. Its food supply has 131 grams a day per person, against 124. In 1961, the [last year of a famine](https://pmc.ncbi.nlm.nih.gov/articles/PMC1127087), China had 39 and the US 95. This dataset gives the calories, protein and fat available per person per day in 187 countries and territories since 1961, from the UN Food and Agriculture Organization (FAO).

This is food available, not food eaten: what households and restaurants throw away is still counted. Surveys of what people eat put the US ahead on protein.

## What stands out

- **China has been level with or ahead of the United States on protein since 2021**, on FAO's current method. Most of China's comes from plants: 53 of its 131 grams are from meat, fish, eggs and milk, against 84 of 124 in the US.
- **China went from second lowest of 153 countries to level with the UK on calories.** It had 1,400 a day per person in 1961, when only Burkina Faso had less. It has 3,500 now, against 3,470 in the UK and 2,720 in India.
- **Food supply has fallen furthest in Syria**, after years of war and drought: from 3,080 calories a day in 2010 to 2,210 in 2024. Yemen fell from 2,100 to 1,700, the lowest of the 181 countries with 2024 figures.
- **The world now gets far more calories from vegetable oil than from meat**: 320 a day per person against 210. In 1961 the two were level at 110. (FAO's new method cut the meat figure by about 15%, so part of the gap is the method.)

## Data

- `food-supply.csv`: calories, protein, fat and animal protein per person per day, one row per area, series and year.
- `calories-by-food-group.csv`: the same calories split into 21 food groups, from cereals and sugar to meat and milk, with plant and animal totals.

## Caveats

- **FAO changed its method and population figures in 2010.** `historic` runs from 1961 to 2013 and `current` from 2010. They overlap for four years and should not be joined. World calories differ by about 1%, Serbia's by 25%. The new method raised China's protein by about 14% and the US's by 7%, so on the old method the two would be about level today.
- **China** here means mainland China. FAO's China total, which adds Hong Kong, Macao and Taiwan, is marked as a `region`, like the world and continents, so filter on `area_type` to avoid double counting.
- **These are estimates**, built from production, trade and stocks. A gap of a few per cent, such as China and the UK on calories, is too small to rank on.
- **Not every country covers every year.** Syria starts in 2010, North Korea stops in 2018 and Cuba in 2019. Somalia, South Sudan and Eritrea are not in the current series. Former countries such as the USSR stop when they split up.

## Source and licence

FAO. 2026. FAOSTAT: [Food Balances (2010-)](https://www.fao.org/faostat/en/#data/FBS) and [Food Balances (-2013, old methodology and population)](https://www.fao.org/faostat/en/#data/FBSH). Accessed on 22 December 2026. Licence: CC-BY-4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en) add that the data must not be used to promote a company or product, or to suggest FAO's endorsement. DataHub reshaped the tables and added ISO codes.

## Upkeep

Updated annually. FAO last updated the current series on 21 December 2026, with figures to 2024. A job checks monthly and publishes if the data check passes.
