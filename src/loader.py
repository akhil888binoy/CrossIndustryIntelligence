import pandas as pd 
from pathlib import Path

def load_csv(csv_path , image_dir):

    df = pd.read_csv(csv_path)

    required = {
        "brand",
        "industry",
        "filename",
        "days_running"
    }

    if not required.issubset(df.columns):
        raise ValueError("Missing required CSV columns")

    valid_ads =[] #ads with image file
    missing_ads=[] #ads without image file

    for index, row in df.iterrows():

        file_name = row["file_name"]
        image_path = Path(image_dir) / file_name

        if not image_path.is_file():
            missing_ads.append(file_name)
            continue

        valid_ads.append({
            "file_name" : file_name,
            "brand" : row["brand"],
            "industry" : row["industry"],
            "days_running" : int(row["days_running"]),
            "image_path": str(image_path)
        })
        
    return valid_ads, missing_ads







    
