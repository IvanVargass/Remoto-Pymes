variable "step_function_name" {
  type        = string
  default     = "my-step-function"
}

variable "role_arn" {
  description = "ARN del rol IAM para Step Functions"
  type        = string
}
