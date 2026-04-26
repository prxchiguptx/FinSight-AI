from modules.ingestor import FinIngestor
from modules.processor import FinProcessor

# Initialize our components
reader = FinIngestor("data/test.pdf")
processor = FinProcessor()

print("--- Step 1: Extracting Text ---")
raw_text = reader.extract_text()

print("--- Step 2: Extracting Companies ---")
entities = processor.get_companies(raw_text)

print(f"\nTotal Companies Found: {len(entities)}")
print("List of Entities:")
for company in sorted(entities):
    print(f"- {company}")