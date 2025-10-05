from sklearn.pipeline import Pipeline
from MLOps_regression_model.config import config
from sklearn.linear_model import LinearRegression
from MLOps_regression_model.processing import data_preprocessing as dpp 

lr_pipeline = Pipeline([
    #('Column renamer', dpp.ColumnRenamer()),
    ('Categorical encoding', dpp.CategoricalEncoder(columns=config.FEATURES_TO_ENCODE)),
    ('Linear Regression', LinearRegression())
])
