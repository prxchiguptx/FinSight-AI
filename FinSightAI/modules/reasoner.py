import os
from dotenv import load_dotenv
from google import genai # Note the new import path

load_dotenv()

class FinReasoner:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("API Key missing from .env!")
        
        # New client initialization
        self.client = genai.Client(api_key=api_key)
        # We are moving to the latest stable model: gemini-3-flash
        self.model_id = "gemini-3-flash-preview"

    def clean_and_map(self, raw_text):
        prompt = f"""
        Role: Senior Equity Research Analyst.
        Task: Analyze the provided financial news and extract corporate relationships.
        
        For each major company found, return exactly this structure:
        - COMPANY NAME: [Name]
        - PARENT/SUBSIDIARY: [Identify relationship if known]
        - IMPACT: [How the news affects this specific entity]
        - COMPETITORS: [List 2 main rivals and their likely market reaction]
        - SENTIMENT: [Positive/Negative/Neutral]

        Text: {raw_text[:15000]}
        """
        response = self.client.models.generate_content(
            model=self.model_id, 
            contents=prompt
        )
        return response.text
    def get_tickers(self, raw_text):
        try:
            # Added "No conversational filler" to the prompt
            prompt = f"""
            Identify exactly 3 stock tickers for companies in this text. 
            Return ONLY the symbols separated by commas. No words, no periods.
            Text: {raw_text[:2000]}
            """
            response = self.client.models.generate_content(
                model=self.model_id, 
                contents=prompt
            )
            # Clean up whitespace and potential quotes
            clean_output = response.text.replace('"', '').replace("'", "").strip()
            return [t.strip() for t in clean_output.split(",")]
        except Exception as e:
            return ["MCD", "ADANIENT.NS"]
    def get_trader_insight(self, company_name, raw_text):
        prompt = f"""
        Role: Professional Stock Market Strategist.
        Company: {company_name}
        Context: Messy OCR financial news.
        
        Task:
        1. Identify if {company_name} is listed. If not, name its listed Parent or Subsidiary.
        2. Analyze the news impact on the stock value (Short-term vs Long-term).
        3. Competitive Edge: How does this news change its position against rivals?
        4. Strategy: Provide a 1-sentence recommendation: [INVEST/HOLD/SELL] with a 'Why'.
        
        Newspaper Content: {raw_text[:8000]}
        """
        response = self.client.models.generate_content(
            model=self.model_id, 
            contents=prompt
        )
        return response.text