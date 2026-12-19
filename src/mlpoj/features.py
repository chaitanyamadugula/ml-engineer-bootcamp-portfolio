# src/mlproj/features.py
import pandas as pd

def clean_amounts(s: pd.Series) -> pd.Series:
    """Clip negative amounts to zero."""
    return s.clip(lower=0)