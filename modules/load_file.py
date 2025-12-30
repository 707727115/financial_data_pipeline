import pandas as pd
import json
import os

def load_file(file_path, file_type='csv', encoding='utf-8'):
    if file_type == 'csv':
        return pd.read_csv(file_path, encoding=encoding)
    elif file_type == 'excel':
        return pd.read_excel(file_path)
    elif file_type == 'json':
        with open(file_path, 'r', encoding=encoding) as f:
            return json.load(f)
    else:
        raise ValueError(f"Unsupported file type: {file_type}")
