variable "step_function_arn" {
  description = "ARN de la Step Function a disparar"
  type        = string
}

variable "role_arn" {
  description = "ARN del rol IAM para EventBridge"
  type        = string
}
