import streamlit as st
import pandas as pd

# Configure page
st.set_page_config(
    page_title="Software Projects Dashboard",
    layout="wide"
)

# Dashboard title
st.title("Major Software Projects Dashboard")

st.write("Dashboard displaying information about major software projects.")

# Create project data
data = {
    "Project Name": [
        "Linux Kernel",
        "React",
        "TensorFlow",
        "Django",
        "Visual Studio Code",
        "CPython"
    ],

    "Main Language": [
        "C",
        "JavaScript",
        "Python",
        "Python",
        "TypeScript",
        "C"
    ],

    "Category": [
        "Operating System",
        "Web Framework",
        "Machine Learning",
        "Web Framework",
        "Code Editor",
        "Programming Language"
    ],

    "Status": [
        "Active",
        "Active",
        "Active",
        "Active",
        "Active",
        "Active"
    ]
}

# Create Pandas DataFrame
df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter Projects")

selected_language = st.sidebar.selectbox(
    "Select Main Language",
    ["All"] + list(df["Main Language"].unique())
)

# Filter the DataFrame
if selected_language == "All":
    filtered_df = df
else:
    filtered_df = df[
        df["Main Language"] == selected_language
    ]

# Display project information
st.subheader("Software Projects Information")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Display total projects
st.write("Total projects displayed:", len(filtered_df))
