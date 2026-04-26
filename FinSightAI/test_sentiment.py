from modules.sentiment import FinSentiment

engine = FinSentiment()

# Testing financial nuance
test_text = "Adani Group shares surged after the company announced record profits."
prediction = engine.analyze(test_text)

print(f"Text: {test_text}")
print(f"Sentiment: {prediction['label']} (Confidence: {prediction['score']:.2f})")