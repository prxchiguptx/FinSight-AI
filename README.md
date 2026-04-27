# FinSight AI 🚀
### Financial News Intelligence Platform

FinSight AI is an AI-powered platform that transforms financial news into structured, analyst-ready insights using NLP, Machine Learning, and Generative AI.

---

## 🌟 Key Highlights

- 📄 Processes financial newspaper PDFs  
- 🧠 Extracts company mentions using spaCy NER  
- 🤖 Generates per-company summaries using LLM (Gemini API)  
- 📊 Performs finance-aware sentiment analysis using FinBERT  
- 📈 Fetches live stock data via yfinance  
- 🔗 Discovers relationships (parent, subsidiary, competitors) using LLM  
- 🌐 Interactive dashboard built with Streamlit  

---

## 🛠️ Tech Stack

- **Language:** Python  
- **NLP:** spaCy, FinBERT  
- **LLM:** Gemini API (Prompt Engineering)  
- **Data:** yfinance, pdfplumber  
- **Frontend/UI:** Streamlit  

---

## 🧠 System Workflow

1. 📥 Input: Financial newspaper PDF  
2. 🧾 Extract text using `pdfplumber`  
3. 🏢 Identify companies using spaCy NER  
4. 🤖 Generate summaries via Gemini API  
5. 📊 Analyze sentiment using FinBERT  
6. 📈 Fetch stock data using yfinance  
7. 🔗 Discover relationships using LLM  
8. 📊 Output insights via Streamlit dashboard  

---

## 📁 Project Structure


FinSightAI/
- │── app.py # Streamlit app entry point
- │── requirements.txt
- │
- ├── data/
- │ └── test.pdf # Sample newspaper PDF
- │
- ├── modules/
- │ ├── ingestor.py # Data ingestion (PDF reading)
- │ ├── processor.py # Text processing
- │ ├── sentiment.py # Sentiment analysis
- │ ├── reasoner.py # AI reasoning (GenAI)
- │ ├── market.py # Market insights logic
- │
- ├── test_*.py # Testing scripts


---

## ⚙️ Installation

### 1. Clone repository

git clone https://github.com/prxchiguptx/FinSight-AI.git


### 2. Navigate to project
cd FinSight-AI/FinSightAI

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run the project
streamlit run app.py


---

## 🔐 Environment Variables

Create a `.env` file:
GEMINI_API_KEY=your_api_key_here

---

## 📄 Sample Input

The project includes a sample newspaper PDF:
data/test.pdf


---

## 📸 Screenshots

<img width="1920" height="1080" alt="Screenshot (335)" src="https://github.com/user-attachments/assets/16496f39-5ba9-46ac-b27e-1c8d29c00704" />
<img width="1920" height="1080" alt="Screenshot (336)" src="https://github.com/user-attachments/assets/1f3c398f-0a45-4ab5-9f33-b0d2a5a9c40a" />
<img width="955" height="170" alt="Screenshot 2026-04-27 230756" src="https://github.com/user-attachments/assets/b855a404-87fa-46b1-a363-40f938c9b067" />

---

## 🎯 Future Scope
- Real-time news ingestion
- Advanced financial knowledge graph
- Deployment on cloud (AWS/GCP)
- Portfolio-level dashboard UI

📌 Status

🚧 In Development

💡 Key Learning Outcomes
- Applied NLP (NER + sentiment) in financial domain
- Integrated LLM APIs with structured pipelines
- Built modular AI system for real-world use case
- Developed end-to-end AI product with UI
