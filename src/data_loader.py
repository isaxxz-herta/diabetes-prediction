import pandas as pd
import config

def load_data():
    data = pd.read_csv(config.dataset_path)

    x = data.drop(columns=[config.target])
    y = data[config.target]

    return x, y