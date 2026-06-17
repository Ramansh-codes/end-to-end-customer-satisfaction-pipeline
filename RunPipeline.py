import logging
logging.basicConfig(level=logging.DEBUG)

from Pipeline.TrainingPipeline import train_pipeline

if __name__ == "__main__":
    train_pipeline(data_path = r"E:\customer_satisfaction\Data\olist_customers_dataset.csv") 