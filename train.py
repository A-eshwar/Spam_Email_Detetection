import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
# pyrefly: ignore [missing-import]
import joblib
import os

def main():
    print("Loading dataset...")
    # Load the dataset
    data_path = os.path.join('Dataset', 'emails.csv')
    df = pd.read_csv(data_path)
    
    # Check for duplicate rows and remove them
    if df.duplicated().sum() > 0:
        df.drop_duplicates(inplace=True)
        print('\nDuplicate rows removed. New shape:', df.shape)
        
    print('\nDistribution of target variable:')
    print(df['spam'].value_counts())
    
    # Define features (X) and target (y)
    X = df['text']
    y = df['spam']
    
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"Shape of X_train: {X_train.shape}")
    print(f"Shape of X_test: {X_test.shape}")
    
    print("Training TF-IDF Vectorizer...")
    # Initialize TF-IDF Vectorizer
    tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
    X_train_tfidf = tfidf_vectorizer.fit_transform(X_train)
    X_test_tfidf = tfidf_vectorizer.transform(X_test)
    
    print("Training Logistic Regression Model...")
    # Initialize and train the Logistic Regression model
    log_reg_model = LogisticRegression(solver='liblinear', random_state=42)
    log_reg_model.fit(X_train_tfidf, y_train)
    
    # Make predictions on the test set
    y_pred = log_reg_model.predict(X_test_tfidf)
    
    # Evaluate the model
    print("\nModel Evaluation:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall: {recall_score(y_test, y_pred):.4f}")
    print(f"F1-Score: {f1_score(y_test, y_pred):.4f}")
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    # Save the model and vectorizer
    print("Saving model and vectorizer...")
    joblib.dump(log_reg_model, 'spam_classifier_model.joblib')
    joblib.dump(tfidf_vectorizer, 'tfidf_vectorizer.joblib')
    print("Done! Model and vectorizer saved successfully.")

if __name__ == '__main__':
    main()
