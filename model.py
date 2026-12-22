from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
FEATURES=["failed_logins","requests","bytes_out","unique_destinations"]

def load_data():
    return pd.read_csv(Path(__file__).parent / "data/sample.csv")

def features(data):
    if not set(FEATURES).issubset(data.columns) or data.empty:
        raise ValueError("Input must contain all four numeric security features")
    x=data[FEATURES].apply(pd.to_numeric,errors="coerce")
    if not np.isfinite(x.to_numpy()).all() or (x<0).any().any():
        raise ValueError("Features must be finite and nonnegative")
    return x

def detect(data, baseline=None, alert_fraction=0.1):
    if not 0<alert_fraction<=0.5:
        raise ValueError("Alert fraction must be within (0, 0.5]")
    x=features(data)
    if baseline is None:
        sample=load_data()
        baseline=sample[sample.is_demo_anomaly==0]
    b=features(baseline)
    forest=IsolationForest(n_estimators=150,random_state=42,contamination="auto").fit(b)
    score=-forest.score_samples(x)
    cutoff=np.quantile(-forest.score_samples(b),1-alert_fraction)
    z=(x-b.mean()).abs()/b.std().replace(0,1).fillna(1)
    result=data.copy()
    result["risk_score"]=score
    result["alert"]=score>cutoff
    result["largest_deviation"]=z.idxmax(axis=1)
    return result.sort_values("risk_score",ascending=False)
