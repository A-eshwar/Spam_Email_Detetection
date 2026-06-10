import streamlit as st
import joblib
import os

st.set_page_config(page_title="Spam Classifier", page_icon="📧")

st.title("📧 Spam Email Classifier")
st.write("Enter the text of an email below to classify whether it is **Spam** or **Not Spam**.")

@st.cache_resource
def load_models():
    model_path = 'spam_classifier_model.joblib'
    vectorizer_path = 'tfidf_vectorizer.joblib'
    
    if os.path.exists(model_path) and os.path.exists(vectorizer_path):
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        return model, vectorizer
    else:
        return None, None

model, vectorizer = load_models()

if model is None or vectorizer is None:
    st.error("Model files not found. Please run train.py first.")
else:
    email_text = st.text_area("Email Text:", height=200, placeholder="Paste email content here...")
    
    if st.button("Classify", type="primary"):
        if not email_text.strip():
            st.warning("Please enter some text to classify.")
        else:
            try:
                # Transform the text using vectorizer
                text_vectorized = vectorizer.transform([email_text])
                
                # Predict
                prediction = model.predict(text_vectorized)
                result = "Spam" if prediction[0] == 1 else "Not Spam"
                
                # Display Results
                st.subheader("Result")
                if result == "Spam":
                    st.error(f"🚨 **{result}**")
                else:
                    st.success(f"✅ **{result}**")
                    
                # Get probability
                probabilities = model.predict_proba(text_vectorized)
                spam_prob = probabilities[0][1] * 100
                
                st.write(f"Confidence (Spam Probability): **{spam_prob:.2f}%**")
                
            except Exception as e:
                st.error(f"An error occurred during prediction: {e}")
