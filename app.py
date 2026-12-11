import boto3

ssm = boto3.client("ssm", region_name="ap-south-1")

username = ssm.get_parameter(Name="/iam-role-demo/username", WithDecryption=False)["Parameter"]["Value"]
password = ssm.get_parameter(Name="/iam-role-demo/password", WithDecryption=False)["Parameter"]["Value"]

print("Username:", username)
print("Password:", password)
