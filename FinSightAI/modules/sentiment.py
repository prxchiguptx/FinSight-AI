from transformers import BertTokenizer, BertForSequenceClassification, pipeline

class FinSentiment:
    def __init__(self):
        # We use the ProsusAI implementation of FinBERT
        model_name = "ProsusAI/finbert"
        self.tokenizer = BertTokenizer.from_pretrained(model_name)
        self.model = BertForSequenceClassification.from_pretrained(model_name)
        # The pipeline simplifies the inference process
        self.nlp = pipeline("sentiment-analysis", model=self.model, tokenizer=self.tokenizer)

    def analyze(self, text):
        # FinBERT has a limit of 512 tokens. 
        # For now, we'll truncate the text to fit.
        result = self.nlp(text[:512])
        return result[0] # Returns {'label': 'positive/negative/neutral', 'score': 0.99}