import joblib
import os
from typing import Dict, Any

class SpamClassifier:
    def __init__(self, model_path: str, vectorizer_path: str):
        self.model_path = model_path
        self.vectorizer_path = vectorizer_path
        self.model = None
        self.vectorizer = None

    def load_model(self):
        """
        Load serialized model and vectorizer.
        """
        if not os.path.exists(self.model_path) or not os.path.exists(self.vectorizer_path):
            raise FileNotFoundError("Model or Vectorizer artifacts not found. Please run training script first.")
        
        self.model = joblib.load(self.model_path)
        self.vectorizer = joblib.load(self.vectorizer_path)

    def predict(self, message: str) -> Dict[str, Any]:
        """
        Predict if a message is spam or ham.
        """
        if self.model is None or self.vectorizer is None:
            self.load_model()

        # Transform input text
        input_data_features = self.vectorizer.transform([message])
        
        # Predict
        prediction = self.model.predict(input_data_features)
        
        # In our encoding: 1 is ham, 0 is spam
        result = "Ham Mail" if prediction[0] == 1 else "Spam Mail"
        is_spam = prediction[0] == 0

        # Optional: Get confidence (Logistic Regression supports predict_proba)
        probabilities = self.model.predict_proba(input_data_features)[0]
        confidence = float(max(probabilities))

        return {
            "prediction": result,
            "is_spam": bool(is_spam),
            "confidence": confidence
        }
