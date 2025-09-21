variable "aws_region" {
  type    = string
  default = "us-east-1"
  description = "AWS region to deploy"
}

provider "aws" {
  region = var.aws_region
}
