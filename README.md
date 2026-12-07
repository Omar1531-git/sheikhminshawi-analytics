# sheikhminshawi.com — Listening Analytics

I built [sheikhminshawi.com](https://sheikhminshawi.com), an audio streaming platform with 1,000+ recordings preserving the legacy of Sheikh Al-Minshawi. This project analyses how people actually use it, and turns that into product decisions.

**📈 Live dashboard:** [Tableau Public](https://public.tableau.com/views/SheikhminshawiListeningDashboard/Sheikhminshawi_comListeningDashboard)

![Sheikh Minshawi listening dashboard](docs/dashboard.png)

## Business questions
1. How many people use the site, and how much do they listen?
2. Do listeners finish what they start, and does that differ by platform?
3. What is stopping people from finishing recordings?
4. How much of the library is actually being discovered?

## Approach
1. **Extract:** pulled the site's event data from PostgreSQL with SQL.
2. **Model:** organised it into a star schema (fact and dimension tables). See [`docs/data_model.md`](docs/data_model.md).
3. **Clean:** removed early test traffic (before 12 Sep 2026) and excluded the "other"/unknown platform group.
4. **Visualise:** built a Tableau dashboard with month-over-month KPIs, completion by platform and a listener map.
5. **Dig deeper:** used Python (pandas) to explain *why* the platform gap exists. See [`analysis/insights.py`](analysis/insights.py).

## Key findings (Sep – Nov 2026)
| Finding | Evidence |
|---|---|
| Desktop listeners finish recordings **3× more often** than Android | Completion rate: desktop 26%, iOS 16%, Android 8% |
| The gap is largely **technical**, not behavioural | Android plays fail to load 6.3% of the time vs 0.8% on desktop and iOS; Android listeners also stop early on 54% of plays |
| **Shorter recordings get finished** | Under 15 min: ~30% completed · 30+ min: ~6–7% |
| **Most of the library is undiscovered** | Only 42% of recordings were ever played; the top 10 drive 28% of all plays |
| **Most visits never press play** | Only 25% of sessions start a recording |

## Recommendations
- **Fix audio loading on Android first.** It has the clearest technical cause and affects a large share of listeners.
- **Add "resume where you left off"** or split long recordings into parts.
- **Feature popular and shorter recitations** on the home page to improve discovery.
- **Put a play button above the fold** so first-time visitors can start listening straight away.

## Limitations
- Some traffic is likely bots or VPNs (e.g. data-centre countries), so visitor counts are approximate; I filter to sessions with at least one play where it matters.
- Total users and minutes come from daily totals, so they can't be split by platform or country.
- Three months of data, so weekday/seasonal patterns aren't reliable yet.

## Tools
SQL (PostgreSQL) · Python (pandas) · Tableau · data modelling (star schema)

## Repository
```
analysis/insights.py   Reproduces the key findings from the exported CSVs
docs/data_model.md     Fact and dimension tables used in the analysis
docs/dashboard.png     Dashboard screenshot
```
Raw data isn't included because it contains visitor-level information. To run the script, place the exported CSVs in a local `data/` folder.

---
Built by Omar Aly · [LinkedIn](https://www.linkedin.com/in/omar-aly67) · UNSW Computer Science
