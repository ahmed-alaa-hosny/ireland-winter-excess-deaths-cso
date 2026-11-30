# Ireland: winter deaths against the rest of the year, 2005/06 to 2017/18

![chart](winter_excess_deaths_chart.png)

**Independent learning exercise** on public data (CSO PxStat table VSD01, monthly deaths; VSA111 for a cross-check). Not employer work, no personal data.

## Question
How many more people die per day in an Irish winter than in the rest of the year, and which winters stood out?

## Method
Winter is December to March. For each winter, deaths per day (so February is not understated) are compared with deaths per day in April to November of the same year. The gap is called winter excess here. It is a simple within-year comparison, not an official excess-mortality model.

## Findings
- Average winter: deaths per day were 18.6% above the rest of the year. The range was 12.9% (2011/12) to 29.4% (2017/18).
- In absolute terms winter adds 10 to 23 deaths per day.
- 2017/18 stands out: 101.6 deaths per day in winter against 78.5 in the rest of the year, about 2,800 deaths above the rest-of-year rate. 2008/09 (21.5%) and 2016/17 (23.5%) are the next highest.

## Validation
- The monthly counts (VSD01) sum to 1.0% to 2.7% below the annual deaths occurring in VSA111 (2007-2018; VSA111 starts in 2007), for example 2018: 31,140 against 32,004. I did not find the cause in the table notes, so I treat the two as different definitions. The seasonal comparison uses VSD01 only.
- Deaths per day uses the real number of days in each month, including leap Februaries.

## Limits
- The table ends in 2018, so COVID-19 years are not covered.
- The data does not say what caused the winter rise (cold, flu, respiratory illness or other). No causal claim.
- Winter deaths above the rest-of-year rate is a simple benchmark. An official analysis would also adjust for age and trend.
- The population grew and aged over the period, so levels rise over time. The comparison is within each year to limit that.

## Files
`winter_excess_deaths.py` (downloads the tables and rebuilds everything), `winter_excess_deaths.csv`, chart, `theme.py`.
