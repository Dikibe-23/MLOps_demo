import pandas as pd
import numpy as np
import os
from MLOps_regression_model.config import config 
from MLOps_regression_model.processing.data_management import load_data, save_pipeline
import MLOps_regression_model.pipeline as pl  
from MLOps_regression_model.predict import make_prediction

def run_training():
    """
    Train the model
    
    """
    # Read the data
    train_data = load_data(config.TRAIN_FILE)
    
    # Separate target variable
    #X = df.drop(config.TARGET, axis=1)
    y_train = train_data[config.TARGET]
    X_train = train_data.drop(config.TARGET, axis=1)
    
    # Train the model
    pl.lr_pipeline.fit(X_train, y_train)
    save_pipeline( pipeline_to_save=pl.lr_pipeline)

if __name__ == '__main__':
    run_training()