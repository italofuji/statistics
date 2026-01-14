"""
Utility functions for data exploration and analysis.
"""

from IPython.display import display


def display_dataframe_info(df):
    print(f"\nPrimeiras linhas:")
    display(df.head())
    
    print(f"\nEstatísticas descritivas:")
    display(df.describe())
    
    print(f"\nValores faltantes:")
    display(df.isnull().sum())

def line():
    print(60 * "=")