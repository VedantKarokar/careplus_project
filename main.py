import os
# from src.aws_infra.s3_config import S3Bucket
from dotenv import load_dotenv
# from logging_config.log_config import setup_logging
# from utils.zip_tool import create_zip
from src.aws_infra.iam_config import IAM
from src.aws_infra.redshift_config import Redshift
# logger = setup_logging()

load_dotenv()

# s3 = S3Bucket(bucket=os.getenv("AWS_BUCKET"), region=os.getenv("AWS_DEFAULT_REGION"))

# logger.info("Creating S3 bucket")
# try:
#     s3.create()
#     logger.info("S3 bucket created successfully")
# except Exception as e:
#     logger.error("Failed to create S3 bucket: %s", e)
#     raise e

# logger.info("Creating zip for tickets")
# try:
#     create_zip(
#         filepath=r"src/tickets_pipeline/silver.py", filename=r"tickets_silver.zip"
#     )
# except Exception as e:
#     print(f"Error occurred while creating zip for tickets: {e}")

# try:
#     create_zip(filepath=r"src/logs_pipeline/silver.py", filename=r"logs_silver.zip")
# except Exception as e:
#     print(f"Error occurred while creating zip for logs: {e}")

# IAM_config = IAM(role_name=os.getenv("AWS_ROLE_NAME"), region=os.getenv("AWS_DEFAULT_REGION"))
# IAM_config.create_role()
# # print(IAM_config.create_role()["Role"]["Arn"])
# IAM_config.attach_role_policy(policy_arn="arn:aws:iam::aws:policy/AmazonRedshiftFullAccess")

Redshift_config = Redshift(
    cluster_id="clusterxoxo",
    region=os.getenv("AWS_DEFAULT_REGION"))

Redshift_config.create_cluster(dbname="CareplusSupportDB")