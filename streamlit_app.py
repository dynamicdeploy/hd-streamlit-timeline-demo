import streamlit as st
from streamlit_timeline import st_timeline
import json

# Set page config
st.set_page_config(
    page_title="Streamlit Timeline Demo",
    page_icon="📊",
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
    .section-title {
        color: #333;
        margin: 2rem 0 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Simple header
st.markdown('<h1 class="main-title">📊 Streamlit Timeline Demo</h1>', unsafe_allow_html=True)

# Basic timeline section
st.markdown('<h2 class="section-title">🎯 Basic Timeline</h2>', unsafe_allow_html=True)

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

# Instructions for basic timeline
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

# Groups timeline section
st.markdown('<h2 class="section-title">🎯 Timeline with Groups</h2>', unsafe_allow_html=True)

# Groups timeline data in vis.js format
groups_items = [
    {
        "id": 1,
        "content": "Design Phase",
        "editable": True,
        "start": "2022-08-23",
        "group": 1,
        "description": "UI/UX design and prototyping"
    },
    {
        "id": 2,
        "content": "Development Phase",
        "editable": True,
        "start": "2022-08-23T23:00:00",
        "group": 2,
        "description": "Core development and coding"
    },
    {
        "id": 3,
        "content": "Quality Assurance",
        "editable": False,
        "start": "2022-08-24T16:00:00",
        "group": 1,
        "description": "Testing and quality checks"
    },
    {
        "id": 4,
        "content": "Deployment",
        "editable": False,
        "start": "2022-08-26",
        "end": "2022-09-02",
        "group": 2,
        "description": "Production deployment and monitoring"
    },
    {
        "id": 5,
        "content": "User Testing",
        "editable": True,
        "start": "2022-08-28",
        "group": 1,
        "description": "User acceptance testing"
    },
    {
        "id": 6,
        "content": "Documentation",
        "editable": False,
        "start": "2022-08-29",
        "group": 2,
        "description": "Technical documentation and guides"
    },
    {
        "id": 7,
        "content": "Training",
        "editable": True,
        "start": "2022-08-31",
        "end": "2022-09-03",
        "group": 1,
        "description": "Team training and knowledge transfer"
    },
    {
        "id": 8,
        "content": "Launch",
        "editable": False,
        "start": "2022-09-04T12:00:00",
        "group": 2,
        "description": "Official product launch"
    },
    {"id": 9, "content": "Support", "start": "2022-09-04", "group": 1, "description": "Ongoing support and maintenance"},
    {"id": 10, "content": "Monitoring", "start": "2022-08-24", "group": 2, "description": "Performance monitoring and optimization"},
]

# Groups data
groups = [
    {"id": 1, "content": "Design Team", "style": "color: black; background-color: cyan;"},
    {"id": 2, "content": "Development Team", "style": "color: black; background-color: pink;"},
]

# Groups timeline container
with st.container():
    st.markdown('<div class="timeline-container">', unsafe_allow_html=True)
    
    # Display groups timeline using st_timeline (supports click detection)
    groups_timeline_result = st_timeline(groups_items, groups=groups, options={}, height="400px")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Instructions for groups timeline
st.markdown("### 🎯 Click on any timeline event above to see its raw data below")

# Display the groups timeline result (this shows the clicked event)
if groups_timeline_result:
    st.markdown('<div class="event-display">', unsafe_allow_html=True)
    st.markdown(f"### 📋 Clicked Event: {groups_timeline_result}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Show raw JSON data
    st.markdown("### 📄 Raw Event Data:")
    st.json(groups_timeline_result)
else:
    st.info("👆 Click on any timeline event above to see its raw data")
