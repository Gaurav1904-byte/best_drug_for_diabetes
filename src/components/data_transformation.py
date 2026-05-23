import os
import sys
import pandas as pd
import numpy as np
import pickle

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

from src.utils.exception import CustomException
from src.utils.logger import logging


class DataTransformation:
    def __init__(self):
        self.preprocessor_path = os.path.join("artifacts", "preprocessor.pkl")
        self.target_column = "Outcome"   # 🔁 Change if needed

    def get_preprocessor(self):
        try:
            pipeline = Pipeline(steps=[
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler())
            ])
            return pipeline

        except Exception as e:
            raise CustomException(e, sys)

    def initiate_transformation(self, train_path, test_path):
        try:
            logging.info("Loading train and test data")

            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            # Clean column names
            train_df.columns = train_df.columns.str.strip()
            test_df.columns = test_df.columns.str.strip()

            logging.info(f"Train Columns: {train_df.columns.tolist()}")

            # Validate target column
            if self.target_column not in train_df.columns:
                raise CustomException(
                    f"Target column '{self.target_column}' not found. "
                    f"Available: {train_df.columns.tolist()}",
                    sys
                )

            # Split features and target
            X_train = train_df.drop(columns=[self.target_column])
            y_train = train_df[self.target_column]

            X_test = test_df.drop(columns=[self.target_column])
            y_test = test_df[self.target_column]

            # 🔴 Ensure only numeric columns (important!)
            X_train = X_train.select_dtypes(include=[np.number])
            X_test = X_test.select_dtypes(include=[np.number])

            logging.info(f"Numerical features used: {X_train.columns.tolist()}")

            # Preprocessing
            preprocessor = self.get_preprocessor()

            X_train_scaled = preprocessor.fit_transform(X_train)
            X_test_scaled = preprocessor.transform(X_test)

            # Combine
            train_arr = np.c_[X_train_scaled, y_train.values]
            test_arr = np.c_[X_test_scaled, y_test.values]

            # Save preprocessor
            os.makedirs(os.path.dirname(self.preprocessor_path), exist_ok=True)

            with open(self.preprocessor_path, "wb") as f:
                pickle.dump(preprocessor, f)

            logging.info("Data transformation completed")

            return train_arr, test_arr

        except Exception as e:
            raise CustomException(e, sys)