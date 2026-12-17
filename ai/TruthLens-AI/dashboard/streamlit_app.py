import streamlit as st, pandas as pd, plotly.express as px
import json
from pathlib import Path

st.set_page_config(layout="wide")
st.title("TruthLens AI · Deney laboratuvarı")
d = pd.DataFrame(
    [
        json.loads(f.read_text())
        for f in Path("reports").glob("*_*.json")
        if f.stem.split("_")[0] in ["tr", "liar", "en"] and not f.stem.endswith("_data")
    ]
)
langs = st.multiselect("Deney", d.lang.unique(), default=list(d.lang.unique()))
m = st.selectbox(
    "Ölçüt", ["test_macro", "valid_macro", "auc", "brier", "test_ms", "train_s"]
)
d = d[d.lang.isin(langs)]
st.plotly_chart(px.bar(d, x="model", y=m, color="lang", barmode="group"))
st.download_button("CSV", d.to_csv(index=False), "models.csv")
