import os
import sqlite3
import pandas as pd
from fredapi import Fred

SERIES = {
    "TN_unemp": "TNUR",
    "GA_unemp": "GAUR",
    "AL_unemp": "ALUR",
    "MS_unemp": "MSUR",
    "consumer_delinq": "DRCLACBS",
    "fed_funds": "FEDFUNDS",
}

def main():
    fred = Fred(api_key=os.environ["FRED_API_KEY"])
    data = pd.DataFrame({n: fred.get_series(c) for n, c in SERIES.items()}).ffill()
    data.index.name = "date"
    con = sqlite3.connect("credit_monitor.db")
    data.to_sql("macro_indicators", con, if_exists="replace")
    con.close()
    print(f"Updated {len(data)} rows. Latest month: {data.index.max().date()}")

if __name__ == "__main__":
    main()
