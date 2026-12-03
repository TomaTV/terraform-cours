import sys
import os
import json
import boto3
import zipfile

# ------------------------------------------------------------ Inputs
ENVIRONMENTS = ['dev', 'prd']

if len(sys.argv) != 2:
    print("Usage: deploy.api.py <environment>")
    exit(-1)

env = sys.argv[1]

if env not in ENVIRONMENTS:
    print(f"Invalid environment: {env}")
    exit(-1)

# ------------------------------------------------------------ Paths
home_repo = os.getcwd()
home_api = f"{home_repo}/code/api"
home_env = f"{home_repo}/environments/{env}"

# ------------------------------------------------------------ Variables files
with open(f'{home_env}/deploy.{env}.json', 'r') as config_file:
    config = json.load(config_file)

try:
    import dotenv
    dotenv.load_dotenv(f"{home_env}/.env.{env}.deploy")
    print(f"Loaded .env file")
except:
    print(f"No .env file found")

# ------------------------------------------------------------ Methods

def execute(command):
    if os.system(command) != 0:
        exit(-1)


def update_lambda(function_name, zip_path):
    try:
        client = boto3.client(
            'lambda',
            region_name=config['AWS_REGION'],
            aws_access_key_id=os.getenv(f"TF_{env.upper()}__AWS_ACCESS_KEY"),
            aws_secret_access_key=os.getenv(f"TF_{env.upper()}__AWS_SECRET_KEY")
        )
        client.get_waiter('function_updated_v2').wait(FunctionName=function_name)
        with open(zip_path, 'rb') as zip_file:
            client.update_function_code(FunctionName=function_name, ZipFile=zip_file.read())
        client.get_waiter('function_updated_v2').wait(FunctionName=function_name)
        print(f"Lambda {function_name} updated")
    except Exception as e:
        print(f"Error updating lambda: {e}")
        exit(-1)

# ------------------------------------------------------------ Script
# Build
execute(f"cd {home_api} && npm ci && npm run build")

# Zip
zip_path = f"{home_api}/lambda.zip"
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zip_file:
    zip_file.write(f"{home_api}/dist/index.mjs", "index.mjs")

# Deploy to Lambda
update_lambda(f"{config['APP_NAME']}-{env}-api", zip_path)
