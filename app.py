import streamlit as st
import pandas as pd
from model import load_data,detect,FEATURES
st.set_page_config(page_title="LogSentinel AI",page_icon="📡",layout="wide")
st.title("LogSentinel AI")
st.caption("Unsupervised log-window monitoring")
file=st.sidebar.file_uploader("Optional monitoring CSV",type="csv")
base=st.sidebar.file_uploader("Optional normal baseline CSV",type="csv")
fraction=st.sidebar.slider("Baseline alert fraction",0.01,0.3,0.1,0.01)
st.sidebar.caption("Columns: "+", ".join(FEATURES))
try:
    rows=pd.read_csv(file) if file else load_data()
    result=detect(rows,pd.read_csv(base) if base else None,fraction)
    a,b,c=st.columns(3)
    a.metric("Windows",len(result))
    b.metric("Alerts",int(result.alert.sum()))
    c.metric("Alert rate",f"{result.alert.mean():.1%}")
    st.subheader("Anomaly score by window")
    st.line_chart(result.sort_index()["risk_score"])
    st.subheader("Ranked monitoring windows")
    st.dataframe(result)
    st.download_button("Export ranked alerts",result[result.alert].to_csv(index=False),"alerts.csv")
    st.info("Deviation indicators are context, not causal model explanations. Investigate alerts manually.")
except (ValueError,TypeError) as e:
    st.error(str(e))
