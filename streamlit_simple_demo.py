import streamlit as st
from streamlit_timeline import st_timeline
import json

# Set page config
st.set_page_config(
    page_title="Simple Timeline Demo",
    page_icon="📅",
    layout="wide"
)

# Simple, clean styling focused on the timeline
st.markdown("""
<style>
    .timeline-container {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border: 1px solid #e0e0e0;
    }
    .event-display {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    .main-title {
        text-align: center;
        color: #333;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Simple header
st.markdown('<h1 class="main-title">📅 Simple Timeline Demo</h1>', unsafe_allow_html=True)

# Timeline data in vis.js format
items = [
    {"id": 1, "content": "Project Launch", "start": "2022-10-20", "description": "Initial project kickoff and team formation"},
    {"id": 2, "content": "Research Phase", "start": "2022-10-09", "description": "Market research and competitor analysis"},
    {"id": 3, "content": "Design Sprint", "start": "2022-10-18", "description": "UI/UX design and prototyping"},
    {"id": 4, "content": "Development Start", "start": "2022-10-16", "description": "Core development begins"},
    {"id": 5, "content": "Testing Phase", "start": "2022-10-25", "description": "Quality assurance and testing"},
    {"id": 6, "content": "Product Release", "start": "2022-10-27", "description": "Official product launch"},
]

# Timeline container with elegant styling
with st.container():
    st.markdown('<div class="timeline-container">', unsafe_allow_html=True)
    
    # Display timeline using st_timeline (supports click detection)
    timeline_result = st_timeline(items, groups=[], options={}, height="400px")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Instructions for user interaction
st.markdown("### 🎯 Click on any timeline event above to see its raw data below")

# Display the timeline result (this shows the clicked event)
if timeline_result:
    st.markdown('<div class="event-display">', unsafe_allow_html=True)
    st.markdown(f"### 📋 Clicked Event: {timeline_result}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Show raw JSON data
    st.markdown("### 📄 Raw Event Data:")
    st.json(timeline_result)
else:
    st.info("👆 Click on any timeline event above to see its raw data")