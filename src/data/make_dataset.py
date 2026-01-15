import pandas as pd
import os
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def load_data(input_filepath):
    """ Runs data processing scripts to turn raw data from (../raw) into
        cleaned data ready to be analyzed (saved in ../processed).
    """
    logger.info('making final data set from raw data')
    
    if not os.path.exists(input_filepath):
        raise FileNotFoundError(f"File not found: {input_filepath}")
        
    df = pd.read_csv(input_filepath)
    
    # Basic Validation
    required_cols = ['Depth', 'ROP_AVG']
    missing_cols = [c for c in required_cols if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
        
    # Drop completely empty rows/cols if any (not expected but good practice)
    df.dropna(how='all', inplace=True)
    
    # Fill missing values or drop (Strategy: Drop for now if small datset, or Impute)
    # Given dataset size is small, let's check nulls first.
    # For enterprise, we might impute.
    # df.fillna(method='ffill', inplace=True) # Forward fill for drilling data is often appropriate
    
    return df

def save_data(df, output_filepath):
    output_path = Path(output_filepath)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_filepath, index=False)
    logger.info(f"Saved processed data to {output_filepath}")

if __name__ == '__main__':
    log_fmt = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    logging.basicConfig(level=logging.INFO, format=log_fmt)

    # Resolve paths
    project_dir = Path(__file__).resolve().parents[2]
    input_file = project_dir.joinpath('data', 'drilling_log.csv') # Using the one we copied
    output_file = project_dir.joinpath('data', 'processed', 'drilling_log_processed.csv')
    
    try:
        df = load_data(input_file)
        save_data(df, output_file)
    except Exception as e:
        logger.error(f"Error in data processing: {e}")
