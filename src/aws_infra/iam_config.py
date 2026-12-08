import boto3 as bt3
import json


class IAM:
    def __init__(self, role_name, region):
        self.role = role_name
        self.region = region
        self.client = bt3.client("iam", region_name=region)

    def create_user(self, user_name, **kwargs):
        return self.client.create_user(UserName=user_name)

    def attach_user_policy(self, user_name, policy_arn):
        return self.client.attach_user_policy(
            UserName=user_name,
            PolicyArn=policy_arn
        )

    def create_role(self, **kwargs):
        response = self.client.create_role(
                        RoleName=self.role,
                        AssumeRolePolicyDocument=json.dumps({
                            "Version": "2012-10-17",
                            "Statement": [
                                {
                                    "Effect": "Allow",
                                    "Principal": {"Service": "lambda.amazonaws.com"},
                                    "Action": "sts:AssumeRole",
                                }
                            ],
                        }),
                        MaxSessionDuration=3600,
                        **kwargs,
                    )
        try:
            return dict(response)
        except self.client.exceptions.EntityAlreadyExistsException as e:
            if e.empty() != True:
                return self.client.get_role(RoleName=self.role)

    def attach_policy(self,policy_arn):
        try:
            return self.client.attach_role_policy(
                RoleName=self.role,
                PolicyArn=policy_arn
                )
        except:
            pass