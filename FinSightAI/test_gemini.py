from modules.ingestor import FinIngestor
from modules.reasoner import FinReasoner

reader = FinIngestor("data/test.pdf")
text = reader.extract_text()

reasoner = FinReasoner()
analysis = reasoner.clean_and_map(text)

print("\n--- FinSight AI: Gemini 3 Analysis ---")
print(analysis)