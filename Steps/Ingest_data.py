import logging 

import pandas as pd
from zenml import step

class IngestData:
    """
    Data ingestion class which ingest data from the source and return a DataFrame 
    """
    def __init__(self) -> None:
        """
        Initalize the data ingestion class.
        """
        pass
    def get_data(self, data_path: str) -> pd.DataFrame:
        df = pd.read_csv(data_path)
        return df
@step
def ingest_data(data_path: str) -> pd.DataFrame:
    try:
        ingester = IngestData()
        df = ingester.get_data(data_path)
        return df
    except Exception as e:
        logging.error(e)
        raise e