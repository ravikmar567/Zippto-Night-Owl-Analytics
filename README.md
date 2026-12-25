# Zippto Night Owl | Can each shift pay for itself?

[Live Streamlit dashboard](https://zippto-night-owl-ravi567.streamlit.app/) · [Backup dashboard](https://zippto-night-owl-8w-4931.thankfulmesa256.chatgpt.site) · [Hosted PDF](https://github.com/ravikmar567/Zippto-Night-Owl-Analytics/blob/main/Report.pdf)

[Decision memo](CFO.pdf) · [Report](Report.pdf) · [12 answers with executable SQLite](Answers.md) · [Walkthrough](Walkthrough.md)

Night contribution was **INR -631,513** across 896 shifts. Free delivery increased night frequency by 14.85% but reduced variable contribution per assigned user by INR 12.48. Test paid demand before renewing low-density shifts.

## Run the dashboard

Use Python 3.12 from this directory. The Streamlit app reads the included compressed extract. The separate Dashboard.html opens offline in a modern browser with Report.pdf beside it.

```bash
python -m pip install -r requirements.txt
python test_app.py
python -m streamlit run app.py
```

For Streamlit Community Cloud choose this repository, main branch, app.py and Python 3.12. The lookup is a deterministic filter parser. It does not send data to a language model.

## Reproduce the analysis

```bash
curl -fL https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797833337810-zippto_night_owl_v1.1.zip -o source.zip
python build.py source.zip
python report.py
python web.py
```

Source SHA-256 is 51695f151f550dbf3268389acac242c2fae7973002977125c353b34df342946e. Use the specified snapshot. Report narrative and audit totals are reviewed constants for this release. A new dataset requires new validation and editorial review.

The build creates in-memory SQLite tables raw (ID, UTC flag), orders (clean deliveries), users (assignments joined to customers) and live (week > 0). It runs answers.sql in order and writes Answers.md. Night is [00:00,04:00) IST. Week 1 starts on 28 September 2026. Week 8 ends on 22 November.

- period.csv, cities.csv, hours.csv and weeks.csv contain order means except orders and total_cm. Hour is local hour of placement. Missing hour combinations have no deliveries.
- experiment.csv reports user-level estimates, free minus control, 95% intervals and two-sided p-values. Conversion is in percentage points. Signup days measures tenure at assignment. Late minus early compares weekly averages across halves.
- dashboard.csv.gz excludes source customer IDs, rider IDs, exact timestamps and order IDs. Stable pseudonymous buyer keys support repeat counts. Filters retain original shift allocations.
- build.py prints raw quality diagnostics, day comparison, relative lift bounds and rolling forecast errors. report.py renders the memo and eight-page report. AI review and limitations appear on page 5.
