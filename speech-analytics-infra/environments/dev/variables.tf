variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "input_bucket_name" {
  type = string
  description = "Bucket name where Genesys drops raw audio"
}

variable "output_bucket_name" {
  type = string
  description = "Bucket where processed transcripts will be written"
}

variable "step_function_name" {
  description = "Nombre de la Step Function"
  type        = string
}
