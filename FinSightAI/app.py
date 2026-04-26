import streamlit as st
import os
from modules.ingestor import FinIngestor
from modules.processor import FinProcessor
from modules.reasoner import FinReasoner
from modules.market import FinMarket

# 1. Cache the AI models (Resources)
@st.cache_resource
def load_systems():
    return FinProcessor(), FinReasoner(), FinMarket()

# 2. Cache the heavy OCR output (Data)
@st.cache_data
def get_pdf_text(file_path):
    ingestor = FinIngestor(file_path)
    return ingestor.extract_text()

# Initialize models
processor, reasoner, market = load_systems()

st.set_page_config(page_title="FinSight AI", layout="wide")
st.title("📈 FinSight AI: Newspaper Intelligence")

with st.sidebar:
    st.header("Settings")
    uploaded_file = st.file_uploader("Upload ET PDF", type="pdf")

if uploaded_file:
    # Save the uploaded file
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    with st.spinner("Processing Financial Data..."):
        # Use the cached function to avoid re-running OCR on every click
        raw_text = get_pdf_text("temp.pdf")
        
        # UI Layout
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("🏦 Market Intelligence: Interactive Deep Dive")
            
            # 1. Extract REAL companies using our spaCy processor
            all_companies = processor.get_companies(raw_text)
            
            # Clean the list to avoid noise
            valid_companies = [c for c in all_companies if len(c) > 3][:10]
            
            st.write("Detected Entities (Click for Deep Dive):")
            
            # 2. Create interactive buttons for each company
            cols = st.columns(3)
            for i, company in enumerate(valid_companies):
                with cols[i % 3]:
                    if st.button(f"🔍 {company}", key=f"btn_{company}"):
                        st.session_state.selected_company = company

            # 3. Handle the "Deep Dive" trigger
            if "selected_company" in st.session_state:
                target = st.session_state.selected_company
                with st.container(border=True):
                    st.markdown(f"### 📈 Deep Dive: {target}")
                    with st.spinner(f"Agent thinking about {target}..."):
                        insight = reasoner.get_trader_insight(target, raw_text)
                        st.markdown(insight)
        with col2:
            st.subheader("Live Market Context")
            
            # Dynamic Ticker Discovery
            with st.spinner("Fetching Tickers..."):
                detected_tickers = reasoner.get_tickers(raw_text[:15000])
            
            for ticker in detected_tickers:
                data = market.get_market_summary(ticker)
                if "error" not in data:
                    st.metric(
                        label=data['ticker'], 
                        value=f"{data['price']} {data['currency']}", 
                        delta=f"{data['change']}%"
                    )