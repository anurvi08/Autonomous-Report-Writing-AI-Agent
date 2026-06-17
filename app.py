import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Autonomous Report Writing AI Agent")

st.title("🤖 Autonomous Report Writing AI Agent")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("📊 Dataset Preview")
    st.dataframe(df.head())

    st.subheader("📈 Dataset Information")

    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    st.subheader("❗ Missing Values")

    st.write(df.isnull().sum())

    st.subheader("📋 Summary Statistics")

    st.write(df.describe())

    numeric_columns = df.select_dtypes(include="number").columns

    if len(numeric_columns) > 0:

        selected_column = st.selectbox(
            "Select Column for Visualization",
            numeric_columns
        )

        fig, ax = plt.subplots()

        ax.hist(df[selected_column])

        ax.set_title(
            f"Distribution of {selected_column}"
        )

        st.pyplot(fig)

        st.subheader("🤖 AI Generated Insights")

        st.write(f"Total Records: {df.shape[0]}")

        avg_value = round(df[selected_column].mean(), 2)
        max_value = df[selected_column].max()
        min_value = df[selected_column].min()

        st.write(f"Average {selected_column}: {avg_value}")
        st.write(f"Highest {selected_column}: {max_value}")
        st.write(f"Lowest {selected_column}: {min_value}")

        st.success(
            f"Observation: The dataset shows values ranging from {min_value} to {max_value}."
        )

        st.info(
            "Recommendation: Focus on high-performing records and investigate unusually low values."
        )

        if st.button("Generate Report"):

            report = f"""
EXECUTIVE SUMMARY

Total Records: {df.shape[0]}

Average {selected_column}: {avg_value}

Highest {selected_column}: {max_value}

Lowest {selected_column}: {min_value}

KEY FINDINGS

• Dataset contains {df.shape[0]} records
• Maximum value observed: {max_value}
• Minimum value observed: {min_value}
• Average value observed: {avg_value}

RECOMMENDATIONS

• Focus on top-performing records
• Investigate unusually low values
• Monitor trends regularly
"""

            st.subheader("📄 Generated Report")

            st.text(report)

            st.download_button(
                "Download Report",
                report,
                file_name="analysis_report.txt"
            )

    else:
        st.warning("No numeric columns found in dataset.")