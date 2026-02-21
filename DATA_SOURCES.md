# Data Sources

The `countries.csv` file was created using data from:

1.  **Country Data**: [mledoze/countries](https://raw.githubusercontent.com/mledoze/countries/master/dist/countries.csv)
    -   Used for country codes, names, and capital names.
2.  **GPS Coordinates**: [World capitals gps (Kaggle)](https://www.kaggle.com/datasets/nikitagrec/world-capitals-gps)
    -   Used to add latitude and longitude for capitals.
3.  **Distance from Coastline**: Calculated using GeoPy and Natural Earth coastline data
    -   Computed as the great circle distance from each capital to the nearest coastline point.
    -   Units: kilometers (km)
4.  **Landlocked Status**: Based on UN geographic classifications
    -   Binary indicator (1 = landlocked, 0 = coastal)
    -   Identifies 44 landlocked countries including 2 doubly landlocked (Liechtenstein, Uzbekistan)
5.  **Island Nations**: Based on geographic definitions
    -   Binary indicator (1 = island nation, 0 = continental)
    -   Includes countries that are entirely composed of islands or archipelagos
6.  **Continent**: Based on UN M49 standard geographic regions
    -   7 continents: Africa, Antarctica, Asia, Europe, North America, Oceania, South America
7.  **Region**: Based on UN M49 standard geographic sub-regions
    -   More granular classification (e.g., Western Europe, Eastern Africa, Caribbean, etc.)
    -   23 distinct regions following UN geoscheme
8.  **Population**: World Bank Open Data API
    -   Indicator: SP.POP.TOTL (Total population)
    -   Source: https://api.worldbank.org/v2/
    -   Data year: 2023 (with fallback to 2022/2021)
    -   Coverage: 215/250 countries
9.  **GDP (current US$)**: World Bank Open Data API
    -   Indicator: NY.GDP.MKTP.CD (GDP in current US dollars)
    -   Source: https://api.worldbank.org/v2/
    -   Data year: 2023 (with fallback to 2022/2021)
    -   Coverage: 198/250 countries
10. **GDP per capita (current US$)**: World Bank Open Data API
    -   Indicator: NY.GDP.PCAP.CD (GDP per capita in current US dollars)
    -   Source: https://api.worldbank.org/v2/
    -   Data year: 2023 (with fallback to 2022/2021)
    -   Coverage: 198/250 countries
11. **Human Development Index (HDI)**: UNDP Human Development Reports
    -   Source: https://hdr.undp.org/data-center/human-development-index
    -   Report: Human Development Report 2023-24
    -   Data year: 2022 (most recent complete dataset)
    -   Coverage: 189/250 countries
    -   Manually curated from official UNDP data
12. **Polity Score**: Polity5 Project, Center for Systemic Peace
    -   Source: https://www.systemicpeace.org/polityproject.html
    -   Dataset: Polity5 Political Regime Characteristics and Transitions, 1800-2018
    -   Downloaded via: https://ourworldindata.org/grapher/democracy-index-polity
    -   Data year: 2018 (most recent complete dataset)
    -   Coverage: 171/250 countries (only independent states with population > 500,000)
    -   Scale: -10 (most autocratic) to +10 (most democratic)
    -   Categories: Autocracies (-10 to -6), Anocracies (-5 to +5), Democracies (+6 to +10)
    -   Citation: Marshall, Monty G. and Ted Robert Gurr. 2020. Polity 5: Political Regime Characteristics and Transitions, 1800-2018. Center for Systemic Peace.
13. **Corruption Perceptions Index (CPI)**: Transparency International
    -   Source: https://www.transparency.org/en/cpi/2024
    -   Dataset: Corruption Perceptions Index 2024
    -   Downloaded via: https://ourworldindata.org/grapher/ti-corruption-perception-index
    -   Data year: 2024 (released February 11, 2025)
    -   Coverage: 185/250 countries (180 countries and territories officially ranked)
    -   Scale: 0 (highly corrupt) to 100 (very clean)
    -   Methodology: Based on 13 external sources including World Bank, World Economic Forum, and expert assessments
    -   Global average: 43/100 (2024)
    -   Citation: Transparency International. 2025. Corruption Perceptions Index 2024. Berlin: Transparency International.
