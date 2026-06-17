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
    def get_data(self) -> pd.DataFrame:
        """
        Returns an panda Data frame and load the data 
        """
        df = pd.read_csv("./Data/olist_customer_dataset.csv")
        return df
@step
def ingest_data()-> pd.DataFrame:
    """
    Args: 
        None 
    Returns: 
        Pd.DataFrame
    """
    try:
        ingester = IngestData()
        df = ingester.get_data()
        return df
    except Exception as e:
        logging.error(e)
        raise e