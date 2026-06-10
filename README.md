# Spam Email Detector 📧

**Live Demo:** [https://spamemaildetetection.streamlit.app/](https://spamemaildetetection.streamlit.app/)

A machine learning application to classify emails as **Spam** or **Not Spam**. This project offers both a Flask and a Streamlit web interface for easy interaction.

## Features
- **Machine Learning Model**: Built using `scikit-learn` and TF-IDF vectorization.
- **Streamlit Application**: A modern, interactive web UI built entirely in Python.
- **Flask Application**: A lightweight web server providing a basic web interface.
- **Pre-trained Models**: Includes pre-trained `.joblib` files so you can start classifying immediately without needing to train a model first.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/A-eshwar/Spam_Email_Detetection.git
   cd Spam_Email_Detetection
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Streamlit App (Recommended UI)
An interactive and beautiful UI to test the classifier. Run the application by double-clicking the helper script:
```bash
.\run_streamlit.bat
```
*(Or manually run: `python -m streamlit run streamlit_app.py`)*

### 2. Flask App
A standard lightweight web application interface. Run the application by double-clicking the helper script:
```bash
.\run.bat
```
*(Or manually run: `python app.py`)*
Then open your browser and navigate to `http://localhost:5000`

### 3. Training the Model
If you wish to modify the dataset and retrain the model from scratch, run:
```bash
python train.py
```
This will process your data and generate a new `spam_classifier_model.joblib` and `tfidf_vectorizer.joblib`.

## Dependencies
- `flask`
- `pandas`
- `scikit-learn`
- `joblib`
- `streamlit`