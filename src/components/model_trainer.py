import pickle
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

class ModelTrainer:
    def __init__(self):
        self.model_path = "artifacts/model.pkl"

    def train(self, X_train, X_test, y_train, y_test):
        model = LogisticRegression(max_iter=1000)

        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        accuracy = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred)

        with open(self.model_path, "wb") as f:
            pickle.dump(model, f)

        return accuracy, report
