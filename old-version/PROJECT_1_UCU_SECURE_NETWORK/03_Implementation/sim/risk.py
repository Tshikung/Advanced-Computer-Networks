"""Risk register scoring: you fill risk_register.csv, this ranks it."""
import pandas as pd
def score(path="risk_register.csv"):
    df = pd.read_csv(path)
    df["risk_score"] = df.likelihood * df.impact
    df["rating"] = pd.cut(df.risk_score, [0, 6, 12, 25], labels=["Low", "Medium", "High"])
    return df.sort_values("risk_score", ascending=False)
