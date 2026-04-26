from modules.ingestor import FinIngestor
from modules.processor import FinProcessor
from modules.sentiment import FinSentiment

# Init
reader = FinIngestor("data/test.pdf")
processor = FinProcessor()
engine = FinSentiment()

# Execution
text = reader.extract_text()
companies = processor.get_companies(text)

print(f"\n--- Financial Intelligence Report ---\n")
# Let's analyze the first 5 companies found to save time
for company in companies[:5]:
    context = processor.get_company_context(text, company)
    if context:
        sentiment = engine.analyze(context)
        print(f"ENTITY: {company}")
        print(f"CONTEXT: {context[:100]}...")
        print(f"SENTIMENT: {sentiment['label']} ({sentiment['score']:.2f})")
        print("-" * 30)