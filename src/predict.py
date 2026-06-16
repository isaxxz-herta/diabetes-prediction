import pandas as pd

def predict(model, input_data):
    return model.predict_proba(input_data)[:, 1][0]