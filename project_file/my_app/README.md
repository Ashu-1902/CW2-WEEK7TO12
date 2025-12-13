# Multi-Domain Intelligence Platform  

## 📌 Project Overview
This project is a **Streamlit-based Multi-Domain Intelligence Platform** developed as part of **Week 11 coursework**.  
The application demonstrates modular backend design, authentication, and service-based architecture while providing a clean interactive dashboard UI.

The system is designed to manage and analyze data across multiple operational domains such as:
- IT Operations
- Cybersecurity
- Data Analytics
- AI Chat Support

---

## 🏗️ Project Structure

```text
project_file/
│
├── my_app/
│   ├── assets/
│   │   └── home.png
│   │
│   ├── models/
│   │   ├── dataset.py
│   │   ├── it_ticket.py
│   │   ├── security_incident.py
│   │   └── user.py
│   │
│   ├── myapp/
│   │   ├── data/
│   │   ├── services/
│   │   │   └── auth.py
│   │   └── utils/
│   │       └── ui.py
│   │
│   ├── pages/
│   │   ├── 0_Login.py
│   │   ├── 1_Domain.py
│   │   ├── 2_Analytics.py
│   │   ├── 3_Settings.py
│   │   └── 4_AI_chat.py
│   │
│   ├── Home.py
│   └── requirements.txt
│
└── README.md
