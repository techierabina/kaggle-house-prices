import os
import zipfile
from kaggle.api.kaggle_api_extended import KaggleApi

def download_data():
    api = KaggleApi()
    api.authenticate()
    os.makedirs('data', exist_ok=True)

    zip_path = 'data/house-prices-advanced-regression-techniques.zip'

    # Download the data (will skip if file is newer, add force=True to overwrite)
    api.competition_download_files('house-prices-advanced-regression-techniques', path='data', quiet=False)
    
    # Unzip the downloaded file
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall('data')
    
    print("Data downloaded and extracted successfully.")

if __name__ == "__main__":
    download_data()
