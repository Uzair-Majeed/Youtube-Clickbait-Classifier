import os
import sys
import joblib
import pandas as pd
import numpy as np
import streamlit as st
from sklearn.base import BaseEstimator, TransformerMixin

# Define constants
BUZZWORDS = ['shocking', 'secret', 'you won\'t believe', 'gone wrong', 'this happens', 'reason why', 'will blow your mind']
MODEL_FILENAME = 'clickbait_model.pkl'

def getCapRatio(text):
    words = text.split()
    if not words:
        return 0
    caps_words = sum(1 for w in words if w.isupper() and len(w) > 1)
    return caps_words / len(words)

def getBuzzWords(headline_text):
    return 1 if any(buzzword.lower() in headline_text.lower() for buzzword in BUZZWORDS) else 0

def featureExtraction(data_frame):
    features_df = pd.DataFrame()
    features_df['title_length'] = data_frame['headline'].apply(lambda x: len(x))
    features_df['exclamation_count'] = data_frame['headline'].apply(lambda x: x.count('!'))
    features_df['question_count'] = data_frame['headline'].apply(lambda x: x.count('?'))
    features_df['caps_ratio'] = data_frame['headline'].apply(getCapRatio)
    features_df['starts_with_num'] = data_frame['headline'].apply(lambda x: 1 if x.strip() and x.strip()[0].isdigit() else 0)
    features_df['has_buzzword'] = data_frame['headline'].apply(getBuzzWords)
    return features_df

class FeatureExtractor(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self
    def transform(self, X):
        temp_df = pd.DataFrame({'headline': X})
        return featureExtraction(temp_df).values

@st.cache_resource
def load_clickbait_model():
    """Loads the pre-trained Logistic Regression classifier pipeline."""
    # Ensure this module's definitions are injected into the __main__ module 
    # so joblib can resolve references to __main__.FeatureExtractor etc.
    main_module = sys.modules['__main__']
    main_module.FeatureExtractor = FeatureExtractor
    main_module.featureExtraction = featureExtraction
    main_module.getCapRatio = getCapRatio
    main_module.getBuzzWords = getBuzzWords
    main_module.BUZZWORDS = BUZZWORDS
    
    app_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(app_dir, MODEL_FILENAME)
    if not os.path.exists(model_path):
        model_path = MODEL_FILENAME # Fallback to cwd
        
    if os.path.exists(model_path):
        return joblib.load(model_path)
    else:
        raise FileNotFoundError(f"Classifier model file '{MODEL_FILENAME}' not found in App directory or current path.")
