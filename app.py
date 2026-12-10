import boto3

ssm = boto3.client("ssm", region_name="ap-south-1")

username = ssm.get_parameter(Name="my-app-username", WithDecryption=True)["Parameter"]["Value"]
password = ssm.get_parameter(Name="my-app-password", WithDecryption=True)["Parameter"]["Value"]

print("Username:", username)
print("Password:", password)
