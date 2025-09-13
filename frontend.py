import streamlit as st
import requests

st.set_page_config(page_title="AI Prescription Verifier", layout="wide")
st.title("🩺 AI Prescription Verifier")

uploaded_file = st.file_uploader(
    "Upload a prescription image or text file",
    type=["jpg", "jpeg", "png", "txt"]
)

if uploaded_file:
    st.info("Processing prescription...")
    files = {
        "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
    }

    try:
        response = requests.post("http://localhost:8000/analyze_prescription", files=files)

        if response.status_code == 200:
            data = response.json()

            if "error" in data and data["error"]:
                st.error(f"❌ Backend error: {data['error']}")
            else:
                st.subheader("🧾 Cleaned Text")
                st.text(data.get("cleaned_text", "No cleaned text returned."))

                st.subheader("💊 Medicines & Dosages (Regex)")
                if data.get("medicines"):
                    for med in data["medicines"]:
                        st.markdown(
                            f"- **{med['medicine']}**: {med['dosage']} ({med['frequency']}) ✅"
                            if med.get("valid")
                            else f"- ❌ `{med['medicine']}`"
                        )
                else:
                    st.info("No medicines detected.")

                st.subheader("🧠 Named Entities (NER)")
                if data.get("ner_entities"):
                    for ent in data["ner_entities"]:
                        st.markdown(f"- `{ent['text']}` → **{ent['entity']}**")
                else:
                    st.info("No named entities found.")
        else:
            st.error(f"❌ Backend returned status code {response.status_code}")
    except Exception as e:
        st.error(f"Connection failed: {e}")