# Crop Recommendation Web App

## Setup
1. Create virtual env (optional)
   python -m venv venv
   source venv/bin/activate   # on windows: venv\Scripts\activate

2. Install dependencies
   pip install -r requirements.txt

## Optional: Train model
Run:
   python model/train_model.py

This will create `model/model.joblib` and `model/encoders.joblib`.

## Run app
   python app.py

Open browser at:
   http://127.0.0.1:5000

If no model is trained, the app uses rule-based recommendations.
