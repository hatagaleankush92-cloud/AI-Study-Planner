import pandas as pd

def load_student_data(path):
    df = pd.read_csv(path)
    return df