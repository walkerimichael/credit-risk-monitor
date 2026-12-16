Credit Risk Monitor

Live dashboard: https://walkerimichael.github.io/credit-risk-monitor
Live risk calculator: https://credit-risk-monitor-bnvbaknjvqxpggqqsxuwyc.streamlit.app

Question: Does adding state-level economic data (unemployment, Fed funds rate) help predict which loans will default?

Short answer: Not in this dataset. Borrower details do nearly all the work. I tested it, measured it, and report it here.

What this project does

• Pulls fresh economic data daily from the Federal Reserve (FRED API): state unemployment, Fed funds rate, consumer loan delinquency.
• Scores loan default risk with a LightGBM model trained on Lending Club loans.
• Refreshes automatically on a schedule using GitHub Actions.
• Shows state-level trends in an interactive dashboard: 51 states, one ring per unemployment tier, dots colored by whether unemployment is rising, flat, or falling.
• Includes a live calculator: enter a loan's details and get its predicted default probability.

Data

Source	What	Size
FRED API	State unemployment, Fed funds rate, consumer loan delinquency	Updated daily
Lending Club (Kaggle)	US consumer loans, 2007-2016	16,764 loans in sample, 21.5% default rate

Method

1. Trained on earlier loans and tested on 2015-2016 loans (time-based split, so the model never sees the future).
2. Baseline features: credit grade, interest rate, FICO score, and other borrower details.
3. Added features: state unemployment rate, change in unemployment, Fed funds rate.
4. Compared performance using AUC.

Results

Model	AUC (2015-2016 test loans)
Borrower details only	0.72
+ state unemployment + Fed funds rate	improved by about 0.001

Finding: Borrower details predict default reasonably well. Adding macro data improved AUC by about 0.001, which is not a meaningful gain. State unemployment changes also showed no detectable link to default rates in 2010-2016, a period with no recession.

Why this matters: A lender scoring loans like these would gain almost nothing from paying for and maintaining a macro data feed. Macro data may still matter in a downturn, but this dataset has no recession to test that.

Limitations

• Lending Club data ends in 2018, so default rates describe that period, not today.
• The sample contains no recession, so the model can't say how macro data behaves in a downturn.
• The calculator is a demonstration on historical consumer loans, not a tool for real lending decisions.
• Dashboard colors reflect unemployment trends, not predicted defaults for each state.

Repo contents

File	Purpose
update_data.py	Fetches FRED data and updates the database
credit_monitor.db	SQLite database of economic data
risk_model.joblib	Trained LightGBM model
app.py	Streamlit loan risk calculator
docs/	Dashboard (served by GitHub Pages)
.github/workflows/	Scheduled daily refresh

Tech stack

Python, LightGBM, pandas, SQLite, FRED API, GitHub Actions, D3.js, Streamlit, GitHub Pages.

Next steps

• Estimate the dollar impact of screening loans with the model.
• Test the macro features on data that includes a recession.
