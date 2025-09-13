from transformers import pipeline

ner_pipeline = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

def extract_entities(text: str):
    entities = ner_pipeline(text)
    return [
        {"text": e["word"], "entity": e["entity_group"]}
        for e in entities
        if not e["word"].startswith("##")
    ]