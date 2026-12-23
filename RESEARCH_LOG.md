# Research log

All research was done on 23 December 2026, with AI help. Exact search strings were not kept, so searches are listed by topic. Figures with their sources are in [data.csv](data.csv).

## Stages

1. **First pass.** Picked the five occupations from Anthropic's labor market paper. Gathered India data on the tech workforce, pay, spending and GDP. Built a first model of one channel: lost city spending. Its middle case (1 in 10 tech jobs gone) lost about 4.9 lakh local jobs; its mild and severe cases ran from 0.6 to 34 lakh. **Superseded** by the model in `model.py`.
2. **Second pass.** Set official figures beside staffing data, company headcounts, surveys and union and worker accounts. Added money sent home to villages, the farm chain, industries, states and pay bands.
3. **Third pass.** Traced major model releases since ChatGPT (30 November 2022), projected AI task length to 2028, and set a central prediction for 2027, 2028 and 2031.
4. **Report page.** Built, then redesigned twice. References looked at for design: published guidance on AI-built front ends, AI 2027, Our World in Data and Anthropic's economic pages.

## Topics searched

| Topic | Main places looked |
|---|---|
| Which jobs AI is used for | Anthropic labor market paper and India country brief |
| AI capability and speed | METR, Remote Labor Index, company release pages, Wikipedia |
| Indian tech workforce and exports | Nasscom, RBI survey (via news), parliament export figures (via news) |
| Hiring and layoffs | Xpheno and Naukri figures (via news), company headcounts, ICRIER survey, union statements, a Blind poll |
| Reliability of official data | Reuters poll of economists, IMF grade (via news), survey definitions |
| Money sent home | The India Forum estimate |
| Farms and food | Reserve Bank price study, ICRIER food demand paper |
| Industries | Home sales, household debt, gold demand, weddings, tractors |
| Other forecasts | NITI Aayog, Goldman Sachs and IMF (both via news) |

## Decisions

- **Stand-in for headcount.** The whole tech industry (59.5 lakh) stands in for the five occupations, because no source counts them alone.
- **Two kinds of figure.** A central prediction (judgement) is kept apart from three stress scenarios (slow, medium, fast).
- **Adoption lag.** The central prediction sits below the fast case because hiring data is mixed and AI still fails many real tasks.
- **Pay bands, not one average.** A few high earners take a large share of pay and save more of it.
- **Money sent home** is treated as a general pattern, sized by an assumed 5% of take-home pay.
- **Official and independent figures are shown side by side.** Weak definitions are reported; no claim of faked data is made.
- **Dropped a column.** A split of buyers of homes, cars and other goods by type of job was removed because the data was mostly not found.

## Dead ends and gaps

- **IT's share of Bengaluru's salaried jobs:** no reliable figure. Sources count different things (more than 10 lakh tech workers; a claim of 26 lakh IT professionals; about 15 lakh establishment workers in 2013).
- **Who buys homes and cars, by type of job:** mostly not found.
- **How tech workers divide their pay:** no source. The split is assumed.
- **Pay spread of tech workers:** no public distribution. The bands are assumed.
- **Headcounts for data entry and medical coding:** no national count.
- **Local jobs supported per tech job in India:** no estimate found.
- **Cab drivers, street vendors and domestic workers who depend on tech pay:** no city count.
- **Some pages could not be opened.** Several figures were read through news reports and not the original releases.

## Checks and limits

- The model's arithmetic can be re-run with `python3 model.py`.
- The page's charts and layout were checked with rendered images, not on a range of real devices.
- Companies that sell AI, staffing firms and industry bodies have their own interests in these numbers.
- METR calls task-length readings above 16 hours unreliable, so the projection shows direction only.
