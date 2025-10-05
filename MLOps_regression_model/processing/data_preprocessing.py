import sys
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
from sklearn.preprocessing import LabelEncoder
from MLOps_regression_model.config import config as cfg
from sklearn.base import BaseEstimator, TransformerMixin


# Define a class function to handle missing data by imputing missing numerical data using the mean
# class MeanImputer(BaseEstimator, TransformerMixin):
#     """
#     Numerical missing value imputer.
    
#     """
    
#     def __init__(self, variables=None):
#         self.variables = variables
        
#     def fit(self, X, y=None):
#         self.mean_imputer_dict  = {}
#         for col in self.variables:
#             self.mean_imputer_dict[col] = X[col].mean()
#         return self
    
        
#     def transform(self, X):
#         X = X.copy()
#         for col in self.variables:
#             X[col].fillna(self.mean_imputer_dict[col], inplace=True)
#         return X

# Define a class function that renames columns to lower case.

# class ColumnRenamer(BaseEstimator, TransformerMixin):
        
#     def __init__(self):
#         # No fitting necessary, just return self
#         pass
    
#     def fit(self, X, y=None):
#         return self
    
#     def transform(self, X, y=None):
#         X = pd.DataFrame(X)
#         X.columns = [col.lower() for col in X.columns]
#         return X
        
          

# We will now define a class function that encodes categorical variables

class CategoricalEncoder(BaseEstimator, TransformerMixin):
    """
    Categorical encoder.
    
    """
    
    def __init__(self, columns=None):
        self.columns = columns
        self.encoder_dict = {}
        
        
    # Fit the labelencoder 
    def fit(self, X, y=None):
        
        X = X.copy()
        
        # logic to detect categorical columns if not provided
        if self.columns is None:
            self.columns = X.select_dtypes(include=['object', 'category']).columns
               
        for col in self.columns:
            le = LabelEncoder()
            le.fit(X[col])
            self.encoder_dict[col] = le
            
        return self
    
    # Transform the columns
    def transform(self, X, y=None):
        X = X.copy()
        for col, le in self.encoder_dict.items():
            X[col] = le.transform(X[col])
        return X
    
    
    