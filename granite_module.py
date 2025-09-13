from transformers import pipeline

# Load Granite model
generator = pipeline(
    "text-generation",
    model="ibm-granite/granite-3.0-1b-a400m-base"
)

def summarize_prescription(text: str) -> dict:
    try:
        prompt = f"Summarize this prescription:\n{text}"
        print("🔍 Input to Granite:", prompt)

        # Generate summary with clean parameters
        output = generator(
            prompt,
            max_new_tokens=256,
            truncation=True,
            do_sample=False
        )

        summary = output[0]["generated_text"].strip()
        return {"granite_summary": summary}

    except Exception as e:
        return {"granite_summary": f"❌ Granite analysis failed: {str(e)}"}