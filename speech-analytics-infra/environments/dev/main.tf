provider "aws" {
  region = var.aws_region
}

module "input_bucket" {
  source       = "../../modules/s3"
  bucket_name  = var.input_bucket_name
  force_destroy = true
  tags = {
    environment = "dev"
    project     = "speech-analytics"
  }
}

module "output_bucket" {
  source       = "../../modules/s3"
  bucket_name  = var.output_bucket_name
  force_destroy = true
  tags = {
    environment = "dev"
    project     = "speech-analytics"
  }
}

module "stepfunctions" {
  source            = "../../modules/stepfunctions"
  step_function_name = "genesys-transcription-stepfunction"
  role_arn          = module.iam.step_function_role_arn
}

module "iam" {
  source            = "../../modules/iam"
  step_function_arn = module.stepfunctions.step_function_arn
}

module "eventbridge" {
  source            = "../../modules/eventbridge"
  step_function_arn = module.stepfunctions.step_function_arn
  role_arn          = module.iam.eventbridge_role_arn
}
