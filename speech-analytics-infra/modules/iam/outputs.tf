output "step_function_role_arn" {
  value = aws_iam_role.step_function_role.arn
}

output "eventbridge_role_arn" {
  value = aws_iam_role.eventbridge_role.arn
}
