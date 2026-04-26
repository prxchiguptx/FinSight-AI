import spacy

class FinProcessor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_md")

    def get_companies(self, text):
        doc = self.nlp(text)
        companies = {ent.text.strip() for ent in doc.ents if ent.label_ == "ORG"}
        return [c for c in companies if len(c) > 2]

    def get_company_context(self, text, company_name):
        doc = self.nlp(text)
        # Extract sentences that contain the company name
        relevant_sentences = [sent.text.strip() for sent in doc.sents if company_name in sent.text]
        # Return the first 2 sentences joined together for better context
        return " ".join(relevant_sentences[:2])