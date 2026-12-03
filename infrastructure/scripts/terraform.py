import os
import sys

# Inputs
if len(sys.argv) < 3:
    print("Usage: python infrastructure/scripts/terraform.py <service> <env> [plan|apply|destroy]")
    exit(-1)

SERVICES = ['fronts']
service = sys.argv[1]
if service not in SERVICES:
    print(f"Service {service} not found")
    exit(-1)

ENVS = ['dev', 'prod']
env = sys.argv[2]
if env not in ENVS:
    print(f"Environment {env} not found")
    exit(-1)

ACTIONS = ['plan', 'apply', 'destroy']
action = sys.argv[3] if len(sys.argv) > 3 else 'apply'
if action not in ACTIONS:
    print(f"Action {action} not found")
    exit(-1)

# Variables
home_repo = os.getcwd()
home_terraform = f"{home_repo}/infrastructure/terraform"
home_env = f"{home_repo}/environments/{env}"

# En CI les variables viennent de GitLab, le fichier .env sert en local
try:
    import dotenv
    if dotenv.load_dotenv(f"{home_env}/.env.{env}.terraform"):
        print(f"Loaded .env file")
    else:
        print(f"No .env file found, using environment variables")
except ImportError:
    print(f"python-dotenv not installed, using environment variables")

REQUIRED = ['AWS_ACCESS_KEY', 'AWS_SECRET_KEY', 'AWS_REGION', 'TFSTATE_BUCKET', 'APP', 'TF_VERSION']
missing = [name for name in REQUIRED if not os.getenv(name)]
if missing:
    print(f"Missing variables: {', '.join(missing)}")
    exit(-1)


# Functions
def execute(command):
    if os.system(command) != 0:
        print(f"Command failed: {command}")
        exit(-1)
    else:
        print(f"Command succeeded: {command}")


# Les clés passent par l'environnement pour ne jamais apparaître dans les commandes ni dans les logs
os.environ['AWS_ACCESS_KEY_ID'] = os.getenv('AWS_ACCESS_KEY')
os.environ['AWS_SECRET_ACCESS_KEY'] = os.getenv('AWS_SECRET_KEY')
os.environ['TF_VAR_aws_access_key'] = os.getenv('AWS_ACCESS_KEY')
os.environ['TF_VAR_aws_secret_key'] = os.getenv('AWS_SECRET_KEY')
os.environ['TF_VAR_aws_app_region'] = os.getenv('AWS_REGION')
os.environ['TF_VAR_app'] = os.getenv('APP')
os.environ['TF_VAR_env'] = env
os.environ['TF_IN_AUTOMATION'] = '1'

# Main
execute(f'tfenv install {os.getenv("TF_VERSION")}')
execute(f'tfenv use {os.getenv("TF_VERSION")}')

# Init terraform
backend_bucket = os.getenv("TFSTATE_BUCKET")
backend_key = f"{os.getenv('APP')}/{env}/terraform.{service}.tfstate"
backend_region = os.getenv("AWS_REGION")
backend_config = f'-backend-config="bucket={backend_bucket}" -backend-config="key={backend_key}" -backend-config="region={backend_region}"'
execute(f"cd {home_terraform}/{service} && terraform init -input=false -reconfigure {backend_config}")

if action == 'plan':
    execute(f"cd {home_terraform}/{service} && terraform plan -input=false")
elif action == 'apply':
    execute(f"cd {home_terraform}/{service} && terraform apply -input=false -auto-approve")
else:
    execute(f"cd {home_terraform}/{service} && terraform destroy -input=false -auto-approve")
