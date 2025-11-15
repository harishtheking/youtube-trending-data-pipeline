import boto3, os, sys
from dotenv import load_dotenv
load_dotenv()
BUCKET = os.getenv("S3_BUCKET")
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")
def load(filename):
    s3 = boto3.client('s3', region_name=AWS_REGION)
    key = f"clean/{filename}"
    s3.upload_file(filename, BUCKET, key)
    print("Uploaded", filename, "-> s3://%s/%s" % (BUCKET, key))
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python load.py clean_YYYY-MM-DD.csv")
    else:
        load(sys.argv[1])
