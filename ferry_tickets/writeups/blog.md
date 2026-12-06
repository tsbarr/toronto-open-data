# What 12 years of ferry tickets say about Toronto Island

The Toronto Island ferry is one of the city's great summer rituals. It turns out it is also a great dataset. The City of Toronto publishes ticket sales and redemptions for the ferry every 15 minutes, and I have been working with that data since 2024. This post looks at almost 12 years of it, from May 2015 to December 2026: two shocks, two record years, and some very clear rhythms in how Torontonians use the island.

## The data

The City's Open Data Portal publishes counts of ferry tickets sold and redeemed in 15-minute intervals, updated hourly, covering online and kiosk sales. One catch: the live file now starts in September 2024. The older history is no longer in it. I had downloaded the full file in October 2024, so I combined that archive with the live data, keeping the City's latest numbers wherever the two overlapped. About 14% of the overlapping intervals had been slightly revised, which is a good reminder that open data changes after it is published.

The result is 287,404 intervals of ticket counts. I use redemptions (tickets actually scanned at the terminal) as the measure of ridership.

![Tickets redeemed per year, 2015 to 2026](figures/yearly_redemptions.png)

## 1. Two shocks, and a full recovery

Two years stand out for the wrong reasons. In 2017, redemptions fell by about half, to roughly 699,000. That was the year of the Lake Ontario flooding: Toronto Island Park was closed from May 4 to July 30, and ferry access was limited to residents and authorized personnel.

In 2020, the pandemic cut redemptions by 71%, to about 375,000. Recovery took two years. By 2022 ridership was back to about 1.35 million, and in 2023 it reached 1.5 million, higher than any year before the pandemic.

## 2. Back-to-back records

The last two years are the busiest in the data. 2025 had about 1.53 million redemptions, and 2026 passed that by the start of December, with 1.65 million redemptions to December 4. (2015 starts in May, so it is not a full year.)

## 3. Summer is a different service

Seasonality is the strongest pattern in the data by far. In August the ferry averages about 10,200 redemptions a day. In January it averages about 500. Averaged over July and August, the ferry is about 17 times busier per day than from December to February.

![Average tickets redeemed per day, by month](figures/monthly_daily_average.png)

## 4. Weekends, middays and a quiet commuter pattern

In summer, an average weekend day carries about 1.7 times as many passengers as a weekday. The busiest time of day is late morning to mid-afternoon: across all days, redemptions peak around noon. On weekends the peak comes around 1:00 PM, at about twice the weekday level for that hour.

The off-season tells a different story. On weekdays from November to March there is a small bump between 8:00 and 10:00 AM and a higher peak between 3:00 and 5:00 PM. That shape looks like regular trips to and from the island, perhaps by residents and people who work there, though the data cannot say who is travelling.

![Average tickets redeemed per hour: weekday vs weekend, and off-season weekdays](figures/hourly_patterns.png)

## 5. Tickets bought in one season, used in another?

Comparing tickets redeemed with tickets sold gives an interesting ratio. In June, about 0.93 tickets are redeemed for every ticket sold. In December, it is about 1.19. Evenings also show more sales than redemptions. One possible explanation is timing: online tickets can be bought in advance, while tickets bought at the terminal must be used the same day. I have not tested that explanation, so treat it as a question for a future post rather than a finding.

## What's next

The dashboard for this project is on Tableau Public: [Toronto Island Ferry: Tickets Sold and Redeemed](https://public.tableau.com/app/profile/tsbarr/viz/TorontoFerryTicketSales_17206436740190/TorontoIslandFerry). The code, including how I combined the archive with the live data, is on GitHub: [tsbarr/toronto-open-data](https://github.com/tsbarr/toronto-open-data/tree/main/ferry_tickets). Next, I want to bring in hourly weather data from Environment Canada, which I have already downloaded, to see how much rain and temperature move ridership on a given day.

## Sources

- City of Toronto Open Data, [Toronto Island Ferry Ticket Counts](https://open.toronto.ca/dataset/toronto-island-ferry-ticket-counts/)
- City of Toronto, [2018 report on the 2017 Toronto Island flooding](https://www.toronto.ca/legdocs/mmis/2018/ex/bgrd/backgroundfile-110695.pdf)
- City of Toronto, [2017 report for action on the flooding](https://www.toronto.ca/legdocs/mmis/2017/cc/bgrd/backgroundfile-105457.pdf)
- City of Toronto, [Ferry tickets](https://www.toronto.ca/ferry)
