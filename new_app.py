import streamlit as st
import pandas as pd
import os
from datetime import datetime

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Student Resource Map",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- GLOBAL STYLES ----------------
st.markdown("""
<style>
    /* Overall page padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Hide default streamlit menu clutter (optional, keep footer/menu accessible) */
    #MainMenu {visibility: visible;}

    /* Page title styling */
    .page-header {
        font-size: 2.1rem;
        font-weight: 700;
        margin-bottom: 0.1rem;
    }
    .page-subtitle {
        color: #6b7280;
        font-size: 1.02rem;
        margin-bottom: 1.5rem;
    }

    /* Card container */
    .custom-card {
        background-color: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 14px;
        padding: 1.4rem 1.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        margin-bottom: 1.2rem;
    }

    /* Feature grid cards on Home */
    .feature-card {
        background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
        border: 1px solid #e5e7eb;
        border-radius: 14px;
        padding: 1.3rem;
        text-align: center;
        height: 100%;
        transition: transform 0.15s ease;
    }
    .feature-card h3 {
        margin: 0.4rem 0 0.2rem 0;
        font-size: 1.05rem;
    }
    .feature-card p {
        color: #6b7280;
        font-size: 0.88rem;
        margin: 0;
    }
    .feature-icon {
        font-size: 2rem;
    }

    /* Status badges */
    .badge {
        display: inline-block;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .badge-available {
        background-color: #dcfce7;
        color: #15803d;
    }
    .badge-occupied {
        background-color: #fee2e2;
        color: #b91c1c;
    }

    /* Sidebar branding */
    .sidebar-title {
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 0;
    }
    .sidebar-caption {
        color: #9ca3af;
        font-size: 0.82rem;
        margin-bottom: 1rem;
    }

    hr {
        margin: 1.2rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HELPERS ----------------
def status_badge(status: str) -> str:
    """Return an HTML badge for a status string."""
    s = str(status).strip().lower()
    if s in ("available",):
        css_class = "badge-available"
    else:
        css_class = "badge-occupied"
    return f'<span class="badge {css_class}">{status}</span>'


def render_table_with_badges(df: pd.DataFrame, status_col: str = "Status"):
    """Render a dataframe as an HTML table with colored status badges."""
    display_df = df.copy()
    if status_col in display_df.columns:
        display_df[status_col] = display_df[status_col].apply(status_badge)
    st.write(
        display_df.to_html(escape=False, index=False),
        unsafe_allow_html=True
    )


def page_header(title: str, subtitle: str = ""):
    st.markdown(f'<div class="page-header">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="page-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def load_csv_safe(path: str):
    if os.path.isfile(path):
        try:
            return pd.read_csv(path)
        except pd.errors.EmptyDataError:
            return None
    return None


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown('<p class="sidebar-title">🎓 Student Resource Map</p>', unsafe_allow_html=True)
    st.markdown('<p class="sidebar-caption">Your one-stop campus companion</p>', unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        [
            "🏠 Home",
            "📚 Resources",
            "🔍 Lost & Found",
            "🍽 Food Availability",
            "📅 Events",
            "🏫 Study Rooms"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.caption(f"📆 {datetime.now().strftime('%A, %d %B %Y')}")
    st.caption("Made for students, by students 💙")

# Normalize page name (strip emoji prefix) so existing logic still works
page = page.split(" ", 1)[1] if " " in page else page

# ================================================================
# HOME
# ================================================================
if page == "Home":
    page_header("Welcome to the Student Resource Map", "Everything you need on campus, in one place.")

    features = [
        ("📚", "Resource Directory", "Discover study spaces, labs, clubs & more"),
        ("🔍", "Lost & Found", "Report or find lost campus items"),
        ("🍽", "Food Availability", "Check what's on the menu right now"),
        ("📅", "Campus Events", "Stay updated on what's happening"),
        ("🏫", "Study Rooms", "Find an open room to study in"),
    ]

    cols = st.columns(len(features))
    for col, (icon, title, desc) in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        st.markdown("""
        **👋 Getting started**

        Use the menu on the left to jump into any module. You can add new resources,
        report lost items, or simply browse live food and study-room availability —
        no login required.
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# ================================================================
# RESOURCES
# ================================================================
elif page == "Resources":
    page_header("📚 Resource Directory", "Browse existing resources or add a new one.")

    with st.expander("➕ Add a New Resource", expanded=False):
        with st.form("add_resource_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                name = st.text_input("Resource Name", placeholder="e.g. Central Library")
                location = st.text_input("Location", placeholder="e.g. Block A, 2nd Floor")
            with c2:
                category = st.selectbox("Category", ["Study Space", "Food", "Lab", "Sports", "Club"])
            description = st.text_area("Description", placeholder="A short description of this resource...")

            submitted = st.form_submit_button("Add Resource", use_container_width=True)

            if submitted:
                if name and location and description:
                    new_data = pd.DataFrame({
                        "Name": [name],
                        "Category": [category],
                        "Location": [location],
                        "Description": [description]
                    })
                    file_exists = os.path.isfile("resources.csv")
                    new_data.to_csv("resources.csv", mode="a", header=not file_exists, index=False)
                    st.success("✅ Resource added successfully!")
                else:
                    st.warning("⚠ Please fill all fields.")

    st.subheader("Available Resources")

    df = load_csv_safe("resources.csv")
    if df is not None and not df.empty:
        search = st.text_input("🔎 Search resources", placeholder="Filter by name, category, or location...")
        if search:
            mask = df.apply(lambda row: row.astype(str).str.contains(search, case=False).any(), axis=1)
            df = df[mask]
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption(f"Showing {len(df)} resource(s).")
    else:
        st.info("No resources added yet. Use the form above to add the first one!")

# ================================================================
# LOST & FOUND
# ================================================================
elif page == "Lost & Found":
    page_header("🔍 Lost & Found", "Report a lost or found item, or browse existing reports.")

    with st.expander("➕ Report an Item", expanded=False):
        with st.form("report_item_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                item = st.text_input("Item Name", placeholder="e.g. Blue Water Bottle")
                location = st.text_input("Location Found", placeholder="e.g. Canteen")
            with c2:
                contact = st.text_input("Contact Number", placeholder="e.g. 98765 43210")

            submitted = st.form_submit_button("Report Item", use_container_width=True)

            if submitted:
                if item and location and contact:
                    data = pd.DataFrame({
                        "Item": [item],
                        "Location": [location],
                        "Contact": [contact]
                    })
                    file_exists = os.path.isfile("lost_found.csv")
                    data.to_csv("lost_found.csv", mode="a", header=not file_exists, index=False)
                    st.success("✅ Item reported successfully!")
                else:
                    st.warning("⚠ Please fill all fields.")

    st.subheader("Reported Items")

    df = load_csv_safe("lost_found.csv")
    if df is not None and not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption(f"{len(df)} item(s) reported so far.")
    else:
        st.info("No items reported yet.")

# ================================================================
# FOOD AVAILABILITY
# ================================================================
elif page == "Food Availability":
    page_header("🍽 Food Availability", "Live status of items at the campus canteen.")

    food_data = pd.DataFrame({
        "Food Item": ["Idli", "Dosa", "Pongal", "Meals", "Sandwich"],
        "Status": ["Available", "Available", "Available", "Out of Stock", "Available"]
    })

    available_count = (food_data["Status"] == "Available").sum()
    m1, m2 = st.columns(2)
    m1.metric("Items Available", available_count)
    m2.metric("Items Out of Stock", len(food_data) - available_count)

    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    render_table_with_badges(food_data)
    st.markdown('</div>', unsafe_allow_html=True)

# ================================================================
# EVENTS
# ================================================================
elif page == "Events":
    page_header("📅 Upcoming Events", "Don't miss out on what's happening on campus.")

    event_data = pd.DataFrame({
        "Event": ["Hackathon", "Sports Day", "Cultural Fest", "Tech Symposium"],
        "Date": ["15 June", "20 June", "30 June", "10 July"],
        "Venue": ["Auditorium", "Ground", "Main Stage", "Seminar Hall"]
    })

    cols = st.columns(len(event_data))
    for col, (_, row) in zip(cols, event_data.iterrows()):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">📌</div>
                <h3>{row['Event']}</h3>
                <p>{row['Date']}<br>{row['Venue']}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("📋 View as table"):
        st.dataframe(event_data, use_container_width=True, hide_index=True)

# ================================================================
# STUDY ROOMS
# ================================================================
elif page == "Study Rooms":
    page_header("🏫 Study Room Availability", "Find a free room before you head over.")

    room_data = pd.DataFrame({
        "Room": ["A101", "A102", "B201", "B202", "C301"],
        "Status": ["Available", "Occupied", "Available", "Occupied", "Available"]
    })

    available_count = (room_data["Status"] == "Available").sum()
    m1, m2 = st.columns(2)
    m1.metric("Rooms Available", available_count)
    m2.metric("Rooms Occupied", len(room_data) - available_count)

    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    render_table_with_badges(room_data)
    st.markdown('</div>', unsafe_allow_html=True)