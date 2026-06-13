import pandas as pd
from typing import Tuple

class DataProcessor:
    @staticmethod
    def clean_data(df: pd.DataFrame) -> pd.DataFrame:
        """
        Handle null values as done in the notebook.
        """
        return df.where((pd.notnull(df)), '')

    @staticmethod
    def encode_labels(df: pd.DataFrame) -> pd.DataFrame:
        """
        Encode labels: spam -> 0, ham -> 1.
        """
        df_encoded = df.copy()
        df_encoded.loc[df_encoded['Category'] == 'spam', 'Category'] = 0
        df_encoded.loc[df_encoded['Category'] == 'ham', 'Category'] = 1
        return df_encoded

    @classmethod
    def prepare_data(cls, df: pd.DataFrame) -> Tuple[pd.Series, pd.Series]:
        """
        Full preprocessing pipeline.
        """
        df = cls.clean_data(df)
        df = cls.encode_labels(df)
        
        X = df['Message']
        Y = df['Category']
        
        return X, Y
