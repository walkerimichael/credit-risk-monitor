import os, json, sqlite3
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

    recent = data.tail(60).ffill().bfill()
    out = {"updated": str(data.index.max().date()), "states": {}, "national": {}}
    for s in STATES:
        series = recent[f"{s}_unemp"].round(2).tolist()
        out["states"][s] = {"unemp": series[-1],
                            "chg_12m": round(series[-1] - series[-13], 2),
                            "history": series}
    out["national"] = {
        "dates": [d.strftime("%Y-%m") for d in recent.index],
        "fed_funds": recent["fed_funds"].round(2).tolist(),
        "consumer_delinq": recent["consumer_delinq"].round(2).tolist(),
    }
    if os.path.exists("state_summary.csv"):
        ss = pd.read_csv("state_summary.csv").set_index("addr_state")
        for s in STATES:
            if s in ss.index:
                out["states"][s]["lc_default_rate"] = round(float(ss.loc[s, "default_rate"]), 4)
                out["states"][s]["lc_loans"] = int(ss.loc[s, "loans"])
    os.makedirs("docs", exist_ok=True)
    with open("docs/data.json", "w") as f:
        json.dump(out, f)
    print(f"Updated {len(data)} rows. Latest month: {data.index.max().date()}. Wrote docs/data.json")

if __name__ == "__main__":
    main()
