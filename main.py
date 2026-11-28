import os
from src.aws_infra.s3_config import S3Bucket
from dotenv import load_dotenv
from logging_config.log_config import setup_logging

logger = setup_logging()

load_dotenv()

s3 = S3Bucket(
    bucket = os.getenv("AWS_BUCKET"), 
    region = os.getenv("AWS_DEFAULT_REGION")
    )

logger.info("Creating S3 bucket")
try:
    s3.create()
    logger.info("S3 bucket created successfully")
except Exception as e:
    logger.error("Failed to create S3 bucket: %s", e)
    raise e