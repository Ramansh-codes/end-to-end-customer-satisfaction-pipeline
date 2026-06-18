from Pipeline.TrainingPipeline import train_pipeline
from zenml.client import Client

if __name__ == "__main__":
    # print(Client().active_stack.experiment_tracker.get_tracking_uri()) # TO get the Local Backend location of the Mlflow to wake it
    train_pipeline(data_path = r"E:\customer_satisfaction\Data\olist_customers_dataset.csv") 


