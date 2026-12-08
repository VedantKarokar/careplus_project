import boto3 as bt3
import os

class Redshift:
    def __init__(self, cluster_id: str, region: str):
        self.cluster_id = cluster_id
        self.region = region
        self.client = bt3.client('redshift', region_name=region)

    def create(self, **kwargs):
        try:
            return self.client.create_cluster(
                DBName='CareplusSupportDB',
                ClusterIdentifier=self.cluster_id,
                ClusterType='single-node',
                NodeType='dc2.large',
                MasterUsername=os.getenv("AWS_REDSHIFT_MASTER_USERNAME"),
                MasterUserPassword=os.getenv("AWS_REDSHIFT_MASTER_PASSWORD"),
                **kwargs
            )
        except:
            pass

    def delete(self, **kwargs):
        try:
            return self.client.delete_cluster(
                ClusterIdentifier=self.cluster_id,
                **kwargs
            )
        except:
            pass