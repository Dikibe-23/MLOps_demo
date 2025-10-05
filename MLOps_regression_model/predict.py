import pandas as pd
import numpy as np
import joblib 
import os
import sys
from MLOps_regression_model.config import config
from MLOps_regression_model.processing.data_management import load_pipeline, load_data

CONFIG_ROOT =os.path.dirname(os.path.abspath(__file__))
sys.path.append(CONFIG_ROOT)
# print(CONFIG_ROOT)


lr_pipe = load_pipeline(config.MODEL_NAME)

# def make_prediction():
    
#     # Read data
#     test_data = load_data(config.TEST_FILE)
    
#     # prediction
#     prediction = lr_pipe.predict(test_data[config.FEATURES])
#     result = {'prediction': prediction}
#     print(result)
#     return prediction

# if __name__ == '__main__':
#     make_prediction()

def make_prediction(input_data):
    
    data = pd.DataFrame(input_data, columns=config.FEATURES)
    
    # prediction
    prediction = lr_pipe.predict(data)
    print(prediction)
    return prediction

# if __name__ == '__main__':
#     make_prediction()
    


