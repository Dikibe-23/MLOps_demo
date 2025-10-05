import os
import pathlib
import sys
import MLOps_regression_model


# BASE_DIR = pathlib.Path(MLOps_regression_model.__file__).resolve().parent
# print(BASE_DIR)  

BASE_DIR = os.path.dirname(MLOps_regression_model.__file__)
DATAPATH = os.path.join(BASE_DIR, 'data')
# print(BASE_DIR)


# Dataset config

# DATAPATH = r"C:\Users\PC\Documents\MLOPS\mlops_venv\dynamic_pricing.csv"

# DATAPATH = os.path.join(BASE_DIR, 'data')

# print(DATAPATH)

TRAIN_FILE = os.path.join(DATAPATH, 'train.csv')
TEST_FILE = os.path.join(DATAPATH, 'test.csv')

# TRAIN_FILE = r"C:\Users\PC\Documents\MLOPS\mlops_venv\train.csv"
# TEST_FILE = r"C:\Users\PC\Documents\MLOPS\mlops_venv\test.csv"



# print(TRAIN_FILE)
# print(TEST_FILE)

# Model file config

MODEL_DIR = os.path.join(BASE_DIR, 'models')
MODEL_NAME = 'LinearRegression.pkl'
# print(MODEL_DIR)

# Dataset features configuration

COLUMNS = ['Number_of_Riders', 'Number_of_Drivers', 'Location_Category', 'Customer_Loyalty_Status', 'Number_of_Past_Rides', 'Average_Ratings', 'Time_of_Booking',	'Vehicle_Type', 'Expected_Ride_Duration', 'Historical_Cost_of_Ride']

TARGET = 'Historical_Cost_of_Ride'
FEATURES = ['Number_of_Riders', 'Number_of_Drivers', 'Location_Category', 'Customer_Loyalty_Status', 'Number_of_Past_Rides', 'Average_Ratings', 'Time_of_Booking',	'Vehicle_Type', 'Expected_Ride_Duration']

NUMERICAL_FEATURES = ['Number_of_Riders', 'Number_of_Drivers', 'Number_of_Past_Rides', 'Average_Ratings', 'expected_ride_duration', 'Historical_Cost_of_Ride']
CATEGORICAL_FEATURES = ['Time_of_Booking',  'Location_Category', 'Customer_Loyalty_Status', 'Vehicle_Type']

FEATURES_TO_ENCODE = CATEGORICAL_FEATURES

# FEATURES_TO_SCALE = NUMERICAL_FEATURES

