import boto3 as bt3
from botocore.exceptions import ClientError
from logging_config.log_config import setup_logging

logger = setup_logging()


class S3Bucket:
    def __init__(self, bucket: str | None, region: str | None):
        self.bucket = bucket
        self.region = region
        self.client = bt3.client("s3", region_name=region)
        pass

    def create_bucket(self, **kwargs):
        try:
            return self.client.create_bucket(
                Bucket=self.bucket,
                CreateBucketConfiguration={"LocationConstraint": self.region},
                **kwargs,
            )
        except ClientError as e:
            logger.error("Failed to create bucket %s: %s", self.bucket, e)
            raise

    def upload(
        self,
        body,
        key,
        content_type="application/octet-stream",
        if_none_match="*",
        **kwargs,
    ):
        try:
            return self.client.put_object(
                Body=body,
                Key=key,
                Bucket=self.bucket,
                ContentType=content_type,
                IfNoneMatch=if_none_match,
                **kwargs,
            )
        except ClientError as e:
            logger.error("Failed to upload %s to %s: %s", key, self.bucket, e)
            raise

    def put_notification_configuration(
        self, bucket, id, lambda_func_arn, s3_object_key, **kwargs
    ):
        try:
            return self.client.put_bucket_notification_configuration(
                Bucket=bucket,
                NotificationConfiguration={
                    "LambdaFunctionConfigurations": [
                        {
                            "Id": id,
                            "LambdaFunctionArn": lambda_func_arn,
                            "Events": ["s3:ObjectCreated:*"],
                            "Filter": {
                                "Key": {
                                    "FilterRules": [
                                        {"Name": "prefix", "Value": s3_object_key},
                                    ]
                                }
                            },
                        },
                    ]
                },
                **kwargs,
            )
        except ClientError as e:
            logger.error(
                "Failed to get notification configuration for bucket %s: %s",
                self.bucket,
                e,
            )
            raise
