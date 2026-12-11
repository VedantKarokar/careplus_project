import os
from dotenv import load_dotenv
import boto3 as bt3
from botocore.exceptions import BotoCoreError, ClientError

from src.logging_config.log_config import setup_logging

logger = setup_logging()

load_dotenv()

class Redshift:
    def __init__(self, cluster_id: str | None, region: str | None):
        self.cluster_id = cluster_id
        self.region = region
        self.client = bt3.client('redshift', region_name=region)

    def create_cluster(self, dbname: str | None,**kwargs):
        try:
            return self.client.create_cluster(
                ClusterIdentifier=self.cluster_id,
                NodeType="dc2.large",
                MasterUsername=os.getenv("AWS_REDSHIFT_MASTER_USERNAME"),
                DBName=dbname,
                MasterUserPassword=os.getenv("AWS_REDSHIFT_MASTER_PASSWORD"),
                ClusterType="single-node",
                IamRoles=[os.getenv("AWS_ROLE_NAME")],
                **kwargs,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to create Redshift cluster %s: %s",
                self.cluster_id,
                error,
            )
            raise

    def delete_cluster(self, **kwargs):
        try:
            return self.client.delete_cluster(
                ClusterIdentifier=self.cluster_id,
                **kwargs,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to delete Redshift cluster %s: %s",
                self.cluster_id,
                error,
            )
            raise