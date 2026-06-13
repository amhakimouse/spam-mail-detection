import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
import os
import sys

# Add parent directory to path to import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.ml.data_processor import DataProcessor

def train():
    data_path = os.path.join('data', 'mail_data.csv')
    if not os.path.exists(data_path):
        # Check if we are running from scripts folder
        data_path = os.path.join('..', 'data', 'mail_data.csv')
        if not os.path.exists(data_path):
             print(f"Error: Dataset not found at {data_path}")
             return

    print("Loading data...")
    raw_df = pd.read_csv(data_path)
    
    print("Preprocessing data...")
    X, Y = DataProcessor.prepare_data(raw_df)
    
    print("Splitting data...")
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=3)
    
    print("Vectorizing text...")
    feature_extraction = TfidfVectorizer(min_df=1, stop_words='english', lowercase=True)
    X_train_features = feature_extraction.fit_transform(X_train)
    X_test_features = feature_extraction.transform(X_test)
    
    # Convert labels to int
    Y_train = Y_train.astype('int')
    Y_test = Y_test.astype('int')
    
    print("Training Logistic Regression model...")
    model = LogisticRegression()
    model.fit(X_train_features, Y_train)
    
    # Evaluation
    train_acc = accuracy_score(Y_train, model.predict(X_train_features))
    test_acc = accuracy_score(Y_test, model.predict(X_test_features))
    
    print(f"Training Accuracy: {train_acc:.4f}")
    print(f"Test Accuracy: {test_acc:.4f}")
    
    # Save artifacts
    models_dir = 'models'
    if not os.path.exists(models_dir):
        # Try relative to script
        models_dir = os.path.join('..', 'models')
        if not os.path.exists(models_dir):
            os.makedirs(models_dir)
    
    model_path = os.path.join(models_dir, 'model.joblib')
    vec_path = os.path.join(models_dir, 'vectorizer.joblib')
    
    joblib.dump(model, model_path)
    joblib.dump(feature_extraction, vec_path)
    
    print(f"Artifacts saved to {models_dir}")

if __name__ == "__main__":
    train()
