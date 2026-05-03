import streamlit as st
import google.generativeai as genai
import os
import pandas as pd
from dotenv import load_dotenv

# Page configuration
st.set_page_config(page_title="Personal Finance Analyst AI", page_icon="💰", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .stApp {
        background-color: #fcfdfd;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_ai_advice(data_summary):
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"""
    You are a professional financial advisor. Analyze the following monthly spending summary and provide:
    1. **Key Observations:** (Where is the user spending the most?)
    2. **Saving Opportunities:** (Specific areas where they can cut back)
    3. **Investment Strategy:** (Brief advice on what to do with remaining savings)
    4. **Budgeting Tip:** (One actionable tip for the next month)
    
    Spending Summary:
    {data_summary}
    """
    response = model.generate_content(prompt)
    return response.text

def main():
    st.title("💰 Personal Finance Analyst AI")
    st.write("Intelligent insights for a healthier financial future.")

    # Sidebar for data input
    with st.sidebar:
        st.header("Enter Monthly Expenses")
        categories = ["Rent/EMI", "Food/Groceries", "Transport", "Entertainment", "Utilities", "Shopping", "Others"]
        expenses = {}
        for cat in categories:
            expenses[cat] = st.number_input(f"{cat} ($)", min_value=0, value=0)
        
        income = st.number_input("Monthly Income ($)", min_value=0, value=0)
        
        analyze_btn = st.button("Analyze My Finances")

    if analyze_btn:
        total_expenses = sum(expenses.values())
        savings = income - total_expenses
        
        # Display Metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Income", f"${income:,}")
        with col2:
            st.metric("Total Expenses", f"${total_expenses:,}", delta=f"-${total_expenses:,}", delta_color="inverse")
        with col3:
            st.metric("Potential Savings", f"${savings:,}", delta=f"+${savings:,}" if savings > 0 else f"${savings:,}")

        # Visualization
        st.subheader("Expense Breakdown")
        df = pd.DataFrame(list(expenses.items()), columns=["Category", "Amount"])
        df = df[df["Amount"] > 0]
        if not df.empty:
            st.bar_chart(df.set_index("Category"))
        
        # AI Advice
        st.subheader("🤖 AI Financial Analysis")
        with st.spinner("Our AI advisor is reviewing your finances..."):
            summary_str = f"Income: {income}\nTotal Expenses: {total_expenses}\nBreakdown: {expenses}"
            advice = get_ai_advice(summary_str)
            st.markdown(advice)

if __name__ == "__main__":
    main()
