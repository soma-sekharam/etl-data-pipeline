import pandas as pd

def extract_data(file_path):
    """
    Reads sales data from a CSV file and returns a Pandas DataFrame.
    """
    data = pd.read_csv(file_path)
    return data