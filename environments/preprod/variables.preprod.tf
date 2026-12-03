variable "aws_access_key" {
    type = string
}

variable "aws_secret_key" {
    type = string
}

variable "aws_app_region" {
    default = "eu-north-1"
}

variable "app" {
    default = "tomatv-iim"
}

variable "env" {
    default = "preprod"
}
