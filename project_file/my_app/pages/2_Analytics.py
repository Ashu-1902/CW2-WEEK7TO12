import streamlit as st
import pandas as pd
import plotly.express as px
from myapp.data.incidents import get_all_incidents
from myapp.data.tickets import get_all_tickets
from myapp.data.datasets import get_all_datasets
from openai import OpenAI
from myapp.utils.ui import set_app_theme

set_app_theme()


if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must log in first")
    st.stop()
# Initialize OpenAI Client using Streamlit secrets
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])


st.set_page_config(page_title="Analytics Dashboard", layout="wide")
st.title("Analytics Dashboard")

def load_cyber_df():
    df = pd.DataFrame(get_all_incidents(), columns=["id", "title", "severity", "status", "date"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


def load_it_df():
    df = pd.DataFrame(get_all_tickets(), columns=["id", "title", "priority", "status", "date"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


def load_ds_df():
    df = pd.DataFrame(get_all_datasets(), columns=["id", "name", "source", "category", "size", "type"])
    return df


tabs = st.tabs(["Cybersecurity", "IT Tickets", "Data Science Datasets"])


with tabs[0]:
    cyber_df = load_cyber_df()
    st.header("Cybersecurity Analytics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Incidents", len(cyber_df))
    col2.metric("Open Incidents", (cyber_df["status"] == "open").sum())
    col3.metric("High Severity", (cyber_df["severity"] == "High").sum())

    st.subheader("Incident Status Count")
    status_count = cyber_df["status"].value_counts().reset_index()
    status_count.columns = ["status", "count"]
    st.plotly_chart(px.bar(status_count, x="status", y="count", title="Incident Status Distribution"), use_container_width=True)

    st.subheader("Severity Distribution")
    severity_count = cyber_df["severity"].value_counts().reset_index()
    severity_count.columns = ["severity", "count"]
    st.plotly_chart(px.pie(severity_count, names="severity", values="count", title="Severity Breakdown"), use_container_width=True)

    st.subheader("Incidents Over Time")
    time_df = cyber_df.dropna(subset=["date"])
    time_df = time_df.groupby(time_df["date"].dt.to_period("M")).size().reset_index(name="count")
    time_df["date"] = time_df["date"].astype(str)
    st.plotly_chart(px.line(time_df, x="date", y="count", markers=True, title="Monthly Incidents"), use_container_width=True)

    st.subheader("Top Incident Titles")
    title_count = cyber_df["title"].value_counts().reset_index()
    title_count.columns = ["title", "count"]
    st.plotly_chart(px.bar(title_count.head(10), x="title", y="count", title="Most Frequent Incident Titles"), use_container_width=True)
    
 



with tabs[1]:
    it_df = load_it_df()
    st.header("IT Ticket Analytics")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Tickets", len(it_df))
    col2.metric("Open Tickets", (it_df["status"] == "open").sum())
    col3.metric("High Priority", (it_df["priority"] == "High").sum())

    st.subheader("Ticket Status Count")
    status_count = it_df["status"].value_counts().reset_index()
    status_count.columns = ["status", "count"]
    st.plotly_chart(px.bar(status_count, x="status", y="count", title="Ticket Status Distribution"), use_container_width=True)

    st.subheader("Priority Distribution")
    priority_count = it_df["priority"].value_counts().reset_index()
    priority_count.columns = ["priority", "count"]
    st.plotly_chart(px.pie(priority_count, names="priority", values="count", title="Priority Breakdown"), use_container_width=True)

    st.subheader("Tickets Over Time")
    time_df = it_df.dropna(subset=["date"])
    time_df = time_df.groupby(time_df["date"].dt.to_period("M")).size().reset_index(name="count")
    time_df["date"] = time_df["date"].astype(str)
    st.plotly_chart(px.line(time_df, x="date", y="count", markers=True, title="Monthly Tickets"), use_container_width=True)

    st.subheader("Top Ticket Titles")
    title_count = it_df["title"].value_counts().reset_index()
    title_count.columns = ["title", "count"]
    st.plotly_chart(px.bar(title_count.head(10), x="title", y="count", title="Most Requested Ticket Issues"), use_container_width=True)
    


with tabs[2]:
    ds_df = load_ds_df()
    st.header("Dataset Metadata Analytics")

    col1, col2 = st.columns(2)
    col1.metric("Total Datasets", len(ds_df))
    col2.metric("Unique Categories", ds_df["category"].nunique())

    st.subheader("Dataset Category Count")
    cat_count = ds_df["category"].value_counts().reset_index()
    cat_count.columns = ["category", "count"]
    st.plotly_chart(px.bar(cat_count, x="category", y="count", title="Datasets by Category"), use_container_width=True)

    st.subheader("Dataset Type Distribution")
    type_count = ds_df["type"].value_counts().reset_index()
    type_count.columns = ["type", "count"]
    st.plotly_chart(px.pie(type_count, names="type", values="count", title="Dataset Types"), use_container_width=True)

    st.subheader("Dataset Size Distribution")
    st.plotly_chart(px.histogram(ds_df, x="size", nbins=20, title="Dataset Size Histogram"), use_container_width=True)

    st.subheader("Datasets by Source")
    source_count = ds_df["source"].value_counts().reset_index()
    source_count.columns = ["source", "count"]
    st.plotly_chart(px.bar(source_count, x="source", y="count", title="Dataset Source Breakdown"), use_container_width=True)

def generate_ai_insights(df, domain_name):
    df_csv = df.to_csv(index=False)

    prompt = f"""
    You are a data analyst. Analyze the following dataset for the domain: {domain_name}.

    Dataset (CSV):
    {df_csv}

    Provide a concise, professional summary including:
    - Key trends
    - Interesting patterns
    - Anomalies or outliers
    - What the organization should pay attention to

    Keep the summary 4–6 sentences long.
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a senior data analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

with tabs[0]:
    st.header("Cybersecurity Analytics")

    st.subheader("AI-Powered Insights")

    if st.button("Generate Cybersecurity Insights"):
        with st.spinner("Analyzing cybersecurity data..."):
            insights = generate_ai_insights(cyber_df, "Cybersecurity")
        st.success("AI Analysis Complete")
        st.write(insights)

with tabs[1]:
    st.header("IT Ticket Analytics")

    st.subheader(" AI-Powered Insights")

    if st.button("Generate IT Insights"):
        with st.spinner("Analyzing IT ticket data..."):
            insights = generate_ai_insights(it_df, "IT Operations")
        st.success("AI Analysis Complete")
        st.write(insights)

with tabs[2]:
    st.header("Data Science Dataset Analytics")

    st.subheader(" AI-Powered Insights")

    if st.button("Generate Data Science Insights"):
        with st.spinner("Analyzing dataset metadata..."):
            insights = generate_ai_insights(ds_df, "Data Science")
        st.success("AI Analysis Complete")
        st.write(insights)
