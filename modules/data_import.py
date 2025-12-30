import pandas as pd
import json

def import_data(file_path, file_type='csv'):
    if file_type == 'csv':
        df = pd.read_csv(file_path)
    elif file_type == 'excel':
        df = pd.read_excel(file_path)
    elif file_type == 'json':
        df = pd.read_json(file_path)
    else:
        raise ValueError("Unsupported file type")
    # 自动识别列类型
    col_types = df.dtypes.apply(lambda x: str(x)).to_dict()
    return df, col_types
