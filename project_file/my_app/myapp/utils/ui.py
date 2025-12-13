import streamlit as st
import base64
from pathlib import Path


def set_app_theme(bg_image_path: str | None = None):
    css = """
    <style>
    /* Remove top dark header */
    header[data-testid="stHeader"] {
        background: transparent !important;
        box-shadow: none !important;
    }

    /* Remove default app background */
    .stApp {
        background: transparent;
    }

    /* Main content background */
    div[data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #2b6df6, #7a5cff, #a65cff);
        background-attachment: fixed;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1b2258, #2b2f77);
        border-right: none;
    }

    section[data-testid="stSidebar"] * {
        color: #ffffff;
    }
    </style>
    """

    if bg_image_path:
        image_path = Path(bg_image_path)
        if image_path.exists():
            encoded = base64.b64encode(image_path.read_bytes()).decode()
            css += f"""
            <style>
            div[data-testid="stAppViewContainer"] {{
                background-image: url("data:image/png;base64,{encoded}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
            }}
            </style>
            """

    st.markdown(css, unsafe_allow_html=True)
