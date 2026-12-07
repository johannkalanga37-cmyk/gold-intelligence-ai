
import streamlit as st

st.set_page_config(
    page_title="Gold Intelligence AI",
    page_icon="🥇",
    layout="wide"
)

st.title("🥇 GOLD INTELLIGENCE AI")

st.subheader("Your Personal Gold Market Learning Assistant")

st.info("Welcome! Your journey into AI-powered market research starts here.")

st.write("### Market Overview")

st.write("Market: XAU/USD (Gold)")

st.write("Research Mode: Educational")

st.write("### What would you like to learn?")

topic = st.selectbox(
    "Choose a topic",
    [
        "Market Structure",
        "Support and Resistance",
        "Candlestick Patterns",
        "RSI Indicator",
        "Moving Averages",
        "Gold Market Volatility"
    ]
)

if st.button("Start Learning"):
    st.success(f"Let's learn about {topic}!")

st.write("---")
st.caption("Gold Intelligence AI | Educational Research Project")
