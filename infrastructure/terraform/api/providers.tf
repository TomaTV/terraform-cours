terraform {
  backend "s3" {
    use_lockfile = true
  }
}

provider "aws" {
  access_key = var.aws_access_key
  secret_key = var.aws_secret_key
  region = var.aws_app_region
}
