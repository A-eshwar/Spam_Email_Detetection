# pyrefly: ignore [missing-import]
from flask import Flask, render_template, request, jsonify
# pyrefly: ignore [missing-import]
import joblib
import os

app = Flask(__name__)

# Global variables for model and vectorizer
model = None
vectorizer = None

def load_models():
    global model, vectorizer
    model_path = 'spam_classifier_model.joblib'
    vectorizer_path = 'tfidf_vectorizer.joblib'
    
    if os.path.exists(model_path) and os.path.exists(vectorizer_path):
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        print("Model and vectorizer loaded successfully.")
    else:
        print("Model files not found. Please run train.py first.")

# Load models on startup
load_models()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None or vectorizer is None:
        return jsonify({'error': 'Model not loaded on server.'}), 500
        
    data = request.get_json()
    if not data or 'email_text' not in data:
        return jsonify({'error': 'No email text provided.'}), 400
        
    email_text = data['email_text']
    
    if not email_text.strip():
        return jsonify({'error': 'Empty email text.'}), 400
        
    try:
        # Transform the text using vectorizer
        text_vectorized = vectorizer.transform([email_text])
        
        # Predict
        prediction = model.predict(text_vectorized)
        
        # Format response
        result = "Spam" if prediction[0] == 1 else "Not Spam"
        
        # We can also get probability if we want
        probabilities = model.predict_proba(text_vectorized)
        spam_prob = probabilities[0][1] * 100
        
        return jsonify({
            'prediction': result,
            'spam_probability': f"{spam_prob:.2f}%"
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
