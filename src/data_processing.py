import pandas as pd

def load_csv_data(path):
    if path is None:
        raise ValueError("Path to file cannot be None")
    
    pd.options.display.float_format = "{:.2f}".format
    df = pd.read_csv(path)

    df = df.drop(['id', 'Unnamed: 32'], axis=1, errors='ignore')
    df['diagnosis'] = df['diagnosis'].map({'M': 1, 'B': 0})
    
    return df
