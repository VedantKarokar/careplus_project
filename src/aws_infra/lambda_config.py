import os
import boto3 as bt3
from botocore.exceptions import BotoCoreError, ClientError

from src.logging_config.log_config import setup_logging

logger = setup_logging()


class Lambda:
    def __init__(self, function_name: str, region: str):
        self.function = function_name
        self.region = region
        self.client = bt3.client("lambda", region_name=region)

    def create_function(self, role, code_file, **kwargs):
        try:
            return self.client.create_function(
                FunctionName=self.function,
                Runtime="python3.12",
                Role=role,
                Handler="...",
                Code={"ZipFile": code_file},
                Timeout=30,
                PackageType="Zip",
                Layers=["string"],
                **kwargs,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to create Lambda function %s: %s",
                self.function,
                error,
            )
            raise

    def update_code(self, code_file, **kwargs):
        try:
            return self.client.update_function_code(
                FunctionName=self.function,
                ZipFile=code_file,
                S3ObjectStorageMode="COPY",
                Publish=True,
                DryRun=False,
                RevisionId="string",
                **kwargs,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to update Lambda function code for %s: %s",
                self.function,
                error,
            )
            raise

    def add_permission(
        self, statement_id, action, principal, source_arn, source_account
    ):
        try:
            return self.client.add_permission(
                FunctionName=self.function,
                StatementId=statement_id,  # "s3-trigger-permission",
                Action=action,  # "lambda:InvokeFunction",
                Principal=principal,  # "s3.amazonaws.com",
                SourceArn=source_arn,  # f'arn:aws:s3:::{os.getenv("AWS_BUCKET")}',
                SourceAccount=source_account,  # f'{os.getenv("AWS_ACCOUNT_ID")}',
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to add permission to Lambda function %s: %s",
                self.function,
                error,
            )
            raise
