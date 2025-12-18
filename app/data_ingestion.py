import pandas as pd
from io import StringIO

def load_uploaded_csv(file_bytes):
    content = file_bytes.decode("utf-8")
    return pd.read_csv(StringIO(content))
