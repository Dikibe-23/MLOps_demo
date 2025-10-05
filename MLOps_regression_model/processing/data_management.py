import os
import pandas as pd
import sys
import joblib
from MLOps_regression_model.config import config

def load_data(file_name):
    
    """ 
    Function to Load data from data path
    
    """
    
    file_path = os.path.join(config.DATAPATH, file_name)
    _data = pd.read_csv(file_path)
    return _data

# Define a function to save pipeline

def save_pipeline(pipeline_to_save):
    """
    Stores output of pipeline, export pickle file of trained model
    
    NOTE: pipeline_to_save is simple the model which we have built
    """
    
    model_name = 'LinearRegression.pkl'
    
    save_path = os.path.join(config.MODEL_DIR, model_name)
    
    joblib.dump(pipeline_to_save, save_path)
    
    print("Saved pipeline:", model_name)
    

# Define a pipeline to import trained model

def load_pipeline(pipeline_to_load):
    
    """
    Importing pickle file of trained model
    
    """
    save_path = os.path.join(config.MODEL_DIR, pipeline_to_load)
    
    trained_model = joblib.load(save_path)
    
    return trained_model        
    