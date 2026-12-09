import boto3 as bt3
import json
from botocore.exceptions import BotoCoreError, ClientError
from src.logging_config.log_config import setup_logging

logger = setup_logging()


class IAM:
    def __init__(self, role_name, region):
        self.role = role_name
        self.region = region
        self.client = bt3.client("iam", region_name=region)

    def create_user(self, user_name, **kwargs):
        try:
            return self.client.create_user(
                UserName=user_name,
                **kwargs,
            )
        except ClientError as error:
            error_code = error.response.get("Error", {}).get("Code")
            if error_code == "EntityAlreadyExists":
                return self.client.get_user(UserName=user_name)
            logger.error("Failed to create IAM user %s: %s", user_name, error)
            raise
        except BotoCoreError as error:
            logger.error("Failed to create IAM user %s: %s", user_name, error)
            raise

    def create_role(self, **kwargs):
        try:
            return dict(
                self.client.create_role(
                    RoleName=self.role,
                    AssumeRolePolicyDocument=json.dumps(
                        {
                            "Version": "2012-10-17",
                            "Statement": [
                                {
                                    "Effect": "Allow",
                                    "Principal": {"Service": "lambda.amazonaws.com"},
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
                return self.client.get_role(RoleName=self.role)
            logger.error("Failed to create IAM role %s: %s", self.role, error)
            raise
        except BotoCoreError as error:
            logger.error("Failed to create IAM role %s: %s", self.role, error)
            raise

    def attach_user_policy(self, user_name, policy_arn):
        try:
            return self.client.attach_user_policy(
                UserName=user_name,
                PolicyArn=policy_arn,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to attach policy %s to IAM user %s: %s",
                policy_arn,
                user_name,
                error,
            )
            raise

    def attach_role_policy(self, policy_arn):
        try:
            return self.client.attach_role_policy(
                RoleName=self.role,
                PolicyArn=policy_arn,
            )
        except (BotoCoreError, ClientError) as error:
            logger.error(
                "Failed to attach policy %s to IAM role %s: %s",
                policy_arn,
                self.role,
                error,
            )
            raise
