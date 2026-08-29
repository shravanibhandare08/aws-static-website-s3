import boto3
import os
import mimetypes

BUCKET_NAME = "aws-static-website-shra-2026-8291"

s3 = boto3.client("s3")

try:
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={
            "LocationConstraint": "ap-south-1"
        }
    )
    print("Bucket created successfully.")

except s3.exceptions.BucketAlreadyOwnedByYou:
    print("Bucket already exists.")

website_folder = "website"

for filename in os.listdir(website_folder):

    filepath = os.path.join(website_folder, filename)

    content_type = mimetypes.guess_type(filepath)[0]

    if content_type is None:
        content_type = "application/octet-stream"

    s3.upload_file(
        filepath,
        BUCKET_NAME,
        filename,
        ExtraArgs={
            "ContentType": content_type
        }
    )

    print(filename, "uploaded successfully.")

print("Website files uploaded successfully!")