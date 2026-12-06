# Toronto Island Ferry: 12 Years of Ticket Data

## Project Overview
An analysis of Toronto Island ferry ticket sales and redemptions from May 2015 to December 2026, using 15-minute counts from the City of Toronto Open Data Portal.

## Business Context
The Toronto Island ferry connects downtown Toronto with Toronto Island Park and serves both visitors and island residents. Understanding when and how much the service is used matters for:
- Service and staffing planning
- Revenue forecasting
- Customer experience

## Technical Approach

### Data Pipeline
- Collected the data through the City's CKAN API (`common/toronto_api.py`)
- The City's live file now starts in September 2024, so I combined it with an archive downloaded in October 2024 (`src/ferry_data.py`): one row per 15-minute timestamp, keeping the City's latest counts where the sources overlap (about 14% of overlapping intervals had been revised)
- Result: 287,404 intervals, May 1, 2015 to December 4, 2026, with coverage checks by year and for gaps

### Analysis and Visualizations
- Yearly, monthly and hourly aggregation in pandas (`src/ferry_analysis.py`, `notebooks/02_exploratory_analyses.ipynb`)
- Three static charts for the write-up (`src/blog_charts.py`, `writeups/figures/`)
- An interactive dashboard on [Tableau Public](https://public.tableau.com/app/profile/tsbarr/viz/TorontoFerryTicketSales_17206436740190/TorontoIslandFerry)

## Key Findings

### Two shocks and a full recovery
- **2017 flooding**: redemptions fell by about half while Toronto Island Park was closed (May 4 to July 30, 2017)
- **2020 pandemic**: redemptions fell 71%
- **Recovery**: by 2023, redemptions (1.50 million) were above any earlier year
- **Records**: 1.53 million in 2025 and 1.65 million in 2026 (to December 4)

### Seasonal patterns
- August averages about 10,200 redemptions a day; January about 500
- July and August are about 17 times busier per day than December to February
- Redemption/sales ratio is lowest in June (0.93) and highest in December (1.19); timing of advance purchases is one possible explanation, not yet tested

### Daily patterns
- **Peak**: late morning to mid-afternoon, highest around noon across all days
- **Weekends**: summer weekend days carry about 1.7 times as many passengers as weekdays, peaking around 1 PM
- **Off-season weekdays** (November to March): a small morning bump (8 to 10 AM) and a higher afternoon peak (3 to 5 PM), a commuter-like shape
- **Evenings** (8 to 11 PM): sales exceed redemptions, consistent with buying ahead

## Ideas This Raises (not tested)
1. Match terminal staffing to the weekend and midday peaks
2. Promote advance online purchase ahead of summer weekends
3. Look at whether off-season service times fit the commuter-like weekday pattern

## Technical Skills Demonstrated
- API data collection and merging sources with overlap checks
- Data cleaning, validation and coverage reporting
- Time series aggregation
- Data visualization (matplotlib, Tableau Public)
- Python (pandas), Git and GitHub

## Future Improvements
1. Join hourly weather data from Environment Canada (already downloaded in `notebooks/03_weather.ipynb`)
2. Forecast daily demand
3. Test the advance-purchase explanation for the redemption/sales ratio

---
*Data: City of Toronto Open Data, Toronto Island Ferry Ticket Counts. Full write-up: `writeups/blog.md`.*
