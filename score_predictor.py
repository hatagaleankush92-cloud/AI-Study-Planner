from sklearn.linear_model import LinearRegression
import numpy as np

def train_model(df):

    X = df[["StudyHours"]]
    y = df["CurrentScore"]

    model = LinearRegression()
    model.fit(X, y)

    return model


def predict_score(model, hours):

    prediction = model.predict(np.array([[hours]]))
    return prediction[0]