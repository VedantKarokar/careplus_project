import boto3 as bt3
import json
from botocore.exceptions import BotoCoreError, ClientError
from src.logging_config.log_config import setup_logging

logger = setup_logging()


class IAM:
    def __init__(self, role_name, region):
        self.role_name = role_name
        self.region = region
        self.client = bt3.client("iam", region_name=region)

    def create_role(self, **kwargs):
        try:
            return dict(
                self.client.create_role(
                    RoleName=self.role_name,
                    AssumeRolePolicyDocument=json.dumps(
                        {
                            "Version": "2012-10-17",
                            "Statement": [
                                {
                                    "Effect": "Allow",
                                    "Principal": {"Service": "redshift.amazonaws.com"},
                                    "Action": "sts:AssumeRole",
                                }
                            ],
                        }
                    ),
                    MaxSessionDuration=3600,
                    **kwargs,
                )
            )
        except ClientError as error:
            error_code = error.response.get("Error", {}).get("Code")
            if error_code == "EntityAlreadyExists":
                return self.client.get_role(RoleName=self.role_name)
            logger.error("Failed to create IAM role %s: %s", self.role_name, error)
            raise
        except BotoCoreError as error:
            logger.error("Failed to create IAM role %s: %s", self.role_name, error)
            raise

    def attach_role_policy(self, policy_arn):
        try:
            return self.client.attach_role_policy(
                RoleName=self.role_name,
                PolicyArn=policy_arn,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to attach policy %s to IAM role %s: %s",
                policy_arn,
                self.role_name,
                error,
            )
            raise
