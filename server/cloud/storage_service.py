
from uuid import uuid4

import boto3
from configuration.config import Config


class StorageService:
    def __init__(self):
        self.s3_client = boto3.client('s3', 
                                      endpoint_url=Config.S3_ENDPOINT,
                                      aws_access_key_id=Config.S3_ACCESS_KEY,
                                      aws_secret_access_key=Config.S3_SECRET_KEY,
                                      region_name="us-east-1")
        
        self.bucket = Config.S3_BUCKET


    def upload_file(self, file, filename):

        extension = filename.split(".")[-1]

        key = f"courses/{uuid4()}.{extension}"

        self.s3_client.upload_fileobj(
            file,
            self.bucket,
            key,
            ExtraArgs={
                "ContentType": "image/" + extension
            }
        )


        return key