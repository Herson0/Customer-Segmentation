from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "Mall_Customers.csv"

# Consistent dashboard palette
PROFILE_COLORS = {
    "Premium Customers": "#7C3AED",       # violet
    "Careful Spenders": "#0F766E",        # teal
    "Enthusiastic Shoppers": "#2563EB",    # blue
    "Budget Customers": "#F59E0B"          # amber
}
GENDER_COLORS = {
    "Female": "#8B5CF6",
    "Male": "#0EA5E9",
    "Unknown": "#94A3B8"
}

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="🛍️",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background: #f5f7fb; }
.block-container { padding-top: 1.6rem; }
.hero {
    padding: 1.5rem 1.8rem; border-radius: 18px;
    background: linear-gradient(115deg,#172554,#4338ca,#7c3aed);
    color: white; margin-bottom: 1.2rem;
}
.hero h1 { color: white; margin: 0; font-size: 2.15rem; }
.hero p { color: #e0e7ff; margin: .4rem 0 0; }
div[data-testid="stMetric"] {
    background: white; padding: 16px; border-radius: 14px;
    border: 1px solid #e5eaf3;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_dataset(path):
    data = pd.read_csv(path)
    data.columns = data.columns.astype(str).str.strip()
    # Normalize common variants so punctuation/spaces cannot break the app.
    normalized = {
        "".join(ch.lower() for ch in col if ch.isalnum()): col
        for col in data.columns
    }
    aliases = {
        "CustomerID": ["customerid", "customer_id"],
        "Gender": ["gender", "genre", "sex"],
        "Age": ["age"],
        "Annual Income (k$)": ["annualincomek", "annualincome", "annualincomeks"],
        "Spending Score (1-100)": ["spendingscore1100", "spendingscore"]
    }
    rename = {}
    for standard, options in aliases.items():
        for option in options:
            if option in normalized:
                rename[normalized[option]] = standard
                break
    data = data.rename(columns=rename)
    required = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]
    missing = [c for c in required if c not in data.columns]
    if missing:
        raise ValueError(
            f"Missing columns: {missing}. Found columns: {data.columns.tolist()}"
        )
    for col in required:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=required).copy()
    if "CustomerID" not in data:
        data["CustomerID"] = range(1, len(data) + 1)
    if "Gender" not in data:
        data["Gender"] = "Unknown"
    data["Gender"] = data["Gender"].fillna("Unknown").astype(str)
    if len(data) < 3:
        raise ValueError("The dataset must contain at least 3 valid customer rows.")
    return data.reset_index(drop=True)

st.markdown("""
<div class="hero">
  <h1>🛍️ Customer Segmentation</h1>
  <p>Understand customer behaviour and discover actionable groups using K-Means clustering.</p>
</div>
""", unsafe_allow_html=True)

if not DATA_PATH.exists():
    st.error("Dataset not found in data/Mall_Customers.csv.")
    st.info("Run run_mac_linux.sh (Mac/Linux) or run_windows.bat (Windows) to set up the project and download the dataset automatically.")
    st.stop()

try:
    df = load_dataset(DATA_PATH)
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()

with st.sidebar:
    st.title("⚙️ Model settings")
    k = st.slider("Number of clusters", 2, 10, 5)
    st.caption("K-Means uses standardized annual income and spending score.")
    st.markdown("---")
    st.write(f"**Dataset:** {DATA_PATH.name}")
    st.write(f"**Valid records:** {len(df)}")

features = ["Annual Income (k$)", "Spending Score (1-100)"]
scaler = StandardScaler()
scaled = scaler.fit_transform(df[features])
model = KMeans(n_clusters=k, random_state=42, n_init=10)
df["Cluster"] = model.fit_predict(scaled)

# Name clusters from their average income/spending position.
centres = df.groupby("Cluster")[features].mean()
income_mid = df[features[0]].median()
spend_mid = df[features[1]].median()

def describe_cluster(row):
    high_income = row[features[0]] >= income_mid
    high_spend = row[features[1]] >= spend_mid
    if high_income and high_spend:
        return "Premium Customers"
    if high_income and not high_spend:
        return "Careful Spenders"
    if not high_income and high_spend:
        return "Enthusiastic Shoppers"
    return "Budget Customers"

centres["Profile"] = centres.apply(describe_cluster, axis=1)
# If two clusters share a descriptive quadrant, keep the labels unique.
profile_map = centres["Profile"].to_dict()
df["Profile"] = df["Cluster"].map(profile_map)

try:
    sil = silhouette_score(scaled, df["Cluster"])
except Exception:
    sil = None

st.subheader("Business snapshot")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Customers", f"{len(df):,}")
m2.metric("Segments", k)
m3.metric("Average age", f"{df['Age'].mean():.1f} years")
m4.metric("Average annual income", f"${df['Annual Income (k$)'].mean():.1f}k")
if sil is not None:
    st.caption(f"Silhouette score: {sil:.3f} · Higher generally indicates better-separated clusters.")

overview, segments, explorer, data_tab = st.tabs(
    ["📊 Overview", "👥 Segments", "🔎 Customer explorer", "📁 Dataset"]
)

with overview:
    left, right = st.columns(2)
    with left:
        gender_counts = df["Gender"].value_counts().rename_axis("Gender").reset_index(name="Customers")
        fig = px.pie(gender_counts, names="Gender", values="Customers",
                     hole=.55, title="Customer gender distribution",
                     color_discrete_map=GENDER_COLORS)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.histogram(df, x="Age", nbins=18, title="Customer age distribution",
                           color_discrete_sequence=["#4F46E5"])
        st.plotly_chart(fig, use_container_width=True)

    fig = px.scatter(
        df, x=features[0], y=features[1], color="Profile",
        hover_data=["CustomerID", "Gender", "Age", "Cluster"],
        title="Income vs. spending score",
        color_discrete_map=PROFILE_COLORS
    )
    fig.update_layout(legend_title_text="Customer profile")
    st.plotly_chart(fig, use_container_width=True)

with segments:
    summary = df.groupby(["Cluster", "Profile"], as_index=False).agg(
        Customers=("CustomerID", "count"),
        Average_Age=("Age", "mean"),
        Average_Income=(features[0], "mean"),
        Average_Spending=(features[1], "mean")
    )
    summary["Share (%)"] = summary["Customers"] / len(df) * 100
    st.dataframe(summary.round(1), use_container_width=True, hide_index=True)

    a, b = st.columns(2)
    with a:
        fig = px.bar(summary, x="Profile", y="Customers", color="Profile", color_discrete_map=PROFILE_COLORS,
                     title="Customers by segment", text="Customers")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        fig = px.bar(summary, x="Profile", y="Average_Spending", color="Profile", color_discrete_map=PROFILE_COLORS,
                     title="Average spending score", text_auto=".1f")
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("**How to interpret the profiles**")
    st.write("- **Premium Customers:** higher income and higher spending.")
    st.write("- **Careful Spenders:** higher income and lower spending.")
    st.write("- **Enthusiastic Shoppers:** lower income and higher spending.")
    st.write("- **Budget Customers:** lower income and lower spending.")
    st.caption("These labels are descriptive summaries based on dataset medians, not fixed business categories.")

with explorer:
    selected = st.selectbox("Choose a profile", ["All profiles"] + sorted(df["Profile"].unique()))
    subset = df if selected == "All profiles" else df[df["Profile"] == selected]
    st.metric("Customers shown", len(subset))
    fig = px.scatter(subset, x=features[0], y=features[1], color="Profile", color_discrete_map=PROFILE_COLORS,
                     hover_data=["CustomerID", "Gender", "Age"],
                     title="Explore customers")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(subset, use_container_width=True, hide_index=True)

with data_tab:
    st.write("Cleaned source data with the cluster and profile assigned.")
    st.dataframe(df, use_container_width=True, hide_index=True)
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download segmented customers", csv,
                       "customer_segmentation_results.csv", "text/csv")

st.markdown("---")
st.caption("Customer Segmentation · Python · Streamlit · Scikit-learn · Plotly")
