import pytest
import pandas as pd
import sys
import os

# Add app to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'backend'))
from app.ml.data_processor import DataProcessor

def test_clean_data():
    df = pd.DataFrame({'Category': ['ham', None], 'Message': ['Hello', None]})
    cleaned_df = DataProcessor.clean_data(df)
    assert cleaned_df['Message'][1] == ''
    assert cleaned_df['Category'][1] == ''

def test_encode_labels():
    df = pd.DataFrame({'Category': ['ham', 'spam'], 'Message': ['A', 'B']})
    encoded_df = DataProcessor.encode_labels(df)
    assert encoded_df['Category'][0] == 1
    assert encoded_df['Category'][1] == 0
