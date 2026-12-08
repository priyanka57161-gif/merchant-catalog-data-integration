import pandas as pd
import json


def load_catalog(file_path):
    if file_path.endswith(".csv"):
        return pd.read_csv(file_path)

    elif file_path.endswith(".json"):
        with open(file_path, "r") as file:
            data = json.load(file)

        return pd.DataFrame(data)

    else:
        raise ValueError("Unsupported file format")
      
