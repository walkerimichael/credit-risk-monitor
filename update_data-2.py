import os
import sqlite3
import pandas as pd
from fredapi import Fred

STATES = ["AL","AK","AZ","AR","CA","CO","CT","DE","DC","FL","GA","HI","ID","IL",
          "IN","IA","KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE",
          "NV","NH","NJ","NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD",
          "TN","TX","UT","VT","VA","WA","WV","WI","WY"]

SERIES = {f"{s}_unemp": f"{s}UR" for s in STATES}
SERIES["consumer_delinq"] = "DRCLACBS"
SERIES["fed_funds"] = "FEDFUNDS"

def main():
    fred = Fred(api_key=os.environ["FRED_API_KEY"])
    data = pd.DataFrame({n: fred.get_series(c) for n, c in SERIES.items()}).ffill()
    data.index.name = "date"
    con = sqlite3.connect("credit_monitor.db")
    data.to_sql("macro_indicators", con, if_exists="replace")
    con.close()
    print(f"Updated {len(data)} rows, {len(data.columns)} columns. Latest month: {data.index.max().date()}")

if __name__ == "__main__":
    main()
