import os
import sys

# Inputs
SERVICES = ['fronts']
service = sys.argv[1]
if service not in SERVICES:
    print(f"Service {service} not found")
    exit(-1)

ENVS = ['dev']
env = sys.argv[2]
if env not in ENVS:
    print(f"Environment {env} not found")
    exit(-1)

# Variables
home_repo = os.getcwd()
home_terraform = f"{home_repo}/infrastructure/terraform"
home_env = f"{home_repo}/environments/{env}"

try:
    import dotenv
    dotenv.load_dotenv(f"{home_env}/.env.{env}.terraform")
    print(f"Loaded .env file")
except:
    print(f"No .env file found")


# Functions
def execute(command):
    if os.system(command) != 0:
        print(f"Command failed: {command}")
        exit(-1)
    else:
        print(f"Command succeeded: {command}")


# Main
execute(f'tfenv use {os.getenv("TF_VERSION")}')

# Init terraform
backend_bucket = os.getenv("TFSTATE_BUCKET")
backend_key = f"{os.getenv('APP')}/{env}/terraform.{service}.tfstate"
backend_region = os.getenv("AWS_REGION")
backend_access_key = os.getenv("AWS_ACCESS_KEY")
backend_secret_key = os.getenv("AWS_SECRET_KEY")
backend_config = f'-backend-config="bucket={backend_bucket}" -backend-config="key={backend_key}" -backend-config="region={backend_region}" -backend-config="access_key={backend_access_key}" -backend-config="secret_key={backend_secret_key}"'
execute(f"cd {home_terraform}/{service} && terraform init {backend_config}")

execute(f"cd {home_terraform}/{service} && terraform apply -auto-approve -var='aws_access_key={backend_access_key}' -var='aws_secret_key={backend_secret_key}'")
