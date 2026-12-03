import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page setup
st.set_page_config(page_title="VIZora Analytics", page_icon="📊", layout="wide")

# Custom CSS for Colorful UI
st.markdown("""
    <style>
    .main-title {
        background: linear-gradient(90deg, #FF4B4B, #FF914D, #6C63FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
    }
    .stMetric {
        background-color: #1E1E2E;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #6C63FF;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-title">📊 VIZora Analytics</h1>', unsafe_allow_html=True)
st.write("Upload your CSV file and see the analytics of dataset.")

# Sidebar styling
st.sidebar.title("🎨 Dashboard Controls")
file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    
    # Top KPI Metrics Cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])
    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    col3.metric("Numeric Columns", len(numeric_cols))

    # Data Preview with Gradient Color
    st.subheader("📋 Data Preview")
    st.dataframe(df.head(10).style.background_gradient(cmap="Blues"), use_container_width=True)

    # Chart Controls
    chart_type = st.sidebar.selectbox(
        "Select Chart Type",
        ["Bar Chart", "Line Chart", "Pie Chart"]
    )
    
    # Color picker for Bar & Line chart
    chart_color = st.sidebar.color_picker("Pick Chart Color 🎨", "#FF4B4B")

    x_col = st.sidebar.selectbox("Select X-axis", df.columns)

    if numeric_cols:
        # Default Y-axis alag rakhne ke liye index check
        default_y = 1 if len(numeric_cols) > 1 and numeric_cols[0] == x_col else 0
        y_col = st.sidebar.selectbox("Select Y-axis", numeric_cols, index=default_y)
        
        st.subheader(f"📈 {chart_type}: {x_col} vs {y_col}")

        # 1. Colorful Bar Chart (Direct x & y, no set_index error)
        if chart_type == "Bar Chart":
            st.bar_chart(df, x=x_col, y=y_col, color=chart_color)

        # 2. Colorful Line Chart
        elif chart_type == "Line Chart":
            st.line_chart(df, x=x_col, y=y_col, color=chart_color)

        # 3. Colorful Pie Chart
        elif chart_type == "Pie Chart":
            if x_col == y_col:
                st.warning("⚠️ Pie Chart ke liye X-axis aur Y-axis alag-alag select karein.")
            else:
                pie_data = df.groupby(x_col)[y_col].sum().head(10) # Top 10 categories taaki clean dikhe
                colors = plt.cm.Set3.colors # Colorful palette
                
                fig, ax = plt.subplots(figsize=(6, 6))
                ax.pie(
                    pie_data,
                    labels=pie_data.index,
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=colors,
                    pctdistance=0.82,
                    wedgeprops={'edgecolor': 'white', 'linewidth': 2}
                )
                # Donut look ke liye center circle
                centre_circle = plt.Circle((0, 0), 0.65, fc='white')
                fig.gca().add_artist(centre_circle)
                ax.axis("equal")
                st.pyplot(fig)

        # Statistics Section
        st.subheader("🧮 Summary Statistics")
        st.dataframe(df[numeric_cols].describe().T.style.background_gradient(cmap="Purples"), use_container_width=True)

    else:
        st.warning("No numeric columns found in data ❌")
else:
    st.info("👈 Shuru karne ke liye left sidebar se koi CSV file upload karein.")