from transformers import pipeline

ner_pipeline = pipeline("ner", model="samant/medical-ner", aggregation_strategy="simple")

def extract_entities(text):
    results = ner_pipeline(text)
    entities = [r["word"] for r in results if r["entity_group"] == "DRUG"]
    return entities