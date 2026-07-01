import pandas as pd


def load_file(filename):
    """
    Reads Excel, CSV or TXT files and returns a pandas DataFrame.
    """

    if filename.lower().endswith(".xlsx"):
        df = pd.read_excel(filename)

    elif filename.lower().endswith(".csv"):
        df = pd.read_csv(filename)

    elif filename.lower().endswith(".txt"):
        df = pd.read_csv(filename, sep=None, engine="python")

    else:
        raise ValueError("Unsupported file format")

    return df
