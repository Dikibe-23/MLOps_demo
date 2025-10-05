import pytest
import os
import sys
import numpy as np

# PACKAGE_ROOT = os.path.dirname(os.path.abspath(__file__))
# sys.path.append(PACKAGE_ROOT)
# print(PACKAGE_ROOT)

from MLOps_regression_model.config import config
from MLOps_regression_model.predict import make_prediction
from MLOps_regression_model.processing.data_management import load_data
from MLOps_regression_model import predict

"""
Here we want to make sure sure that our program does not crash due to certain behaviours, for instance input data type, output.
     
We will test for the following.
    
"""

@pytest.fixture

def single_prediction():
    """
    This function will predict the result of a single record in the dataset.
    
    """
    test_data = load_data(config.TEST_FILE)
    single_record = test_data[0:1]
    result = predict.make_prediction(single_record)
    print(f"predicted outcome: {result}")
    return result
    
    
def test_numpy_array(single_prediction):
    """
    This function will check if the result of our prediction is numpy array or list
    """
    assert isinstance(single_prediction.tolist(), list), f"Expected numpy.ndarray, got {type(single_prediction)}"
    
def test_len_pred(single_prediction):
    
    """
    This function will test the length of our pred is 1
    """
    assert len(single_prediction == 1 ) , f"Expected 1 prediction, got {len(single_prediction)}"

def test_isnumber(single_prediction):
    
    """
    This will check that the prediction is number data type
    """
    assert isinstance(single_prediction[0], np.float64)
    
def test_empty_input():
    
    """
    This function checks if we have an empty input
    
    """
    empty_input = []
    with pytest.raises(ValueError):
        predict.make_prediction(empty_input)
        
    
@pytest.mark.parametrize("test_input", [(2), (3), (4), (5)])

def test_multiple_predictions(test_input):
    
    """
    We want to check the same conditions we have checked on single predictions on multiple predictions.
    """
    test_data = load_data(config.TEST_FILE)
    multiple_records = test_data[test_input:test_input+1]
    result = make_prediction(multiple_records)
    
    assert isinstance(result.tolist(), list), f"Expected numpy.ndarray, got {type(result)}"
    assert len(result == 1 ) , f"Expected 1 prediction, got {len(result)}"
    assert isinstance(result[0], np.float64)
    
    
def test_unexpected_inputdata_format():
    
    """
    This test will ensure the model raises an error when given the wrong data type
    """
    invalid_input = ["invalid string", {"key": "value"}, 12345]
    with pytest.raises((ValueError, TypeError)):
        make_prediction(invalid_input)
    
    
    
    
   

    
    