import streamlit as st
import pandas as pd
import numpy as np
from app.services.auth import DatabaseManager

# Page guard - check authentication
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.error("You must be logged in to view this page")
    if st.button("Go to Login"):
        st.switch_page("Home.py")
    st.stop()

# Page configuration
st.set_page_config(
    page_title="Dashboard - Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

@st.cache_resource
def init_database():
    return DatabaseManager("DATA/intelligence_platform.db")

def main():
    st.title(f"📊 Dashboard - Welcome {st.session_state.username}!")
    
    # Domain selection
    domain = st.sidebar.selectbox(
        "Select Domain",
        ["Cybersecurity", "Data Science", "IT Operations"]
    )
    
    # Logout button
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.role = ""
        st.switch_page("Home.py")
    
    st.sidebar.markdown("---")
    st.sidebar.info(f"Role: {st.session_state.role}")
    
    # Domain-specific content
    if domain == "Cybersecurity":
        show_cybersecurity_dashboard()
    elif domain == "Data Science":
        show_data_science_dashboard()
    else:
        show_it_operations_dashboard()

def show_cybersecurity_dashboard():
    st.header("🔒 Cybersecurity Dashboard")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Threats Detected", 142, delta="+17%")
    with col2:
        st.metric("Vulnerabilities", 28, delta="-3%")
    with col3:
        st.metric("Incidents", 15, delta="+2%")
    with col4:
        st.metric("Avg Response Time", "2.3h", delta="-0.5h")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Threat types chart
        threat_data = pd.DataFrame({
            'Threat Type': ['Malware', 'Phishing', 'DDoS', 'Insider'],
            'Count': [45, 67, 23, 7]
        })
        st.bar_chart(threat_data.set_index('Threat Type'))
    
    with col2:
        # Incident trends
        dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
        incidents = np.random.randint(0, 10, 30)
        trend_data = pd.DataFrame({'Date': dates, 'Incidents': incidents})
        st.line_chart(trend_data.set_index('Date'))

def show_data_science_dashboard():
    st.header("📈 Data Science Dashboard")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Model Accuracy", "94.2%", delta="+2.1%")
    with col2:
        st.metric("Data Quality", "87.5%", delta="+5.3%")
    with col3:
        st.metric("Processing Time", "3.2s", delta="-0.8s")
    with col4:
        st.metric("Active Models", "12", delta="+2")
    
    # Data visualization
    col1, col2 = st.columns(2)
    
    with col1:
        # Model performance
        models = ['Model A', 'Model B', 'Model C', 'Model D']
        accuracy = [0.92, 0.88, 0.94, 0.91]
        perf_data = pd.DataFrame({'Model': models, 'Accuracy': accuracy})
        st.bar_chart(perf_data.set_index('Model'))
    
    with col2:
        # Data distribution
        np.random.seed(42)
        scatter_data = pd.DataFrame({
            'X': np.random.randn(100),
            'Y': np.random.randn(100)
        })
        st.scatter_chart(scatter_data)

def show_it_operations_dashboard():
    st.header("🖥️ IT Operations Dashboard")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Uptime", "99.95%", delta="+0.05%")
    with col2:
        st.metric("Active Tickets", "23", delta="-5")
    with col3:
        st.metric("CPU Usage", "67%", delta="+12%")
    with col4:
        st.metric("Memory Usage", "54%", delta="+8%")
    
    # System monitoring
    col1, col2 = st.columns(2)
    
    with col1:
        # Resource usage
        time_points = ['00:00', '06:00', '12:00', '18:00', '23:59']
        cpu_usage = [45, 30, 75, 65, 40]
        usage_data = pd.DataFrame({'Time': time_points, 'CPU %': cpu_usage})
        st.area_chart(usage_data.set_index('Time'))
    
    with col2:
        # Ticket status
        status_data = pd.DataFrame({
            'Status': ['Open', 'In Progress', 'Resolved', 'Closed'],
            'Count': [8, 12, 25, 45]
        })
        st.bar_chart(status_data.set_index('Status'))

if __name__ == "__main__":
    main()