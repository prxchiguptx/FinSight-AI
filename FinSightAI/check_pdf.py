from modules.ingestor import FinIngestor

try:
    reader = FinIngestor("data/test.pdf")
    content = reader.extract_text()
    print(f"Extraction Successful! Characters found: {len(content)}")
    print("First 100 characters:", content[:100])
except Exception as e:
    print(f"Error: {e}")