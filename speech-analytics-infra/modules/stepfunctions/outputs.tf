output "step_function_arn" {
  description = "ARN de la Step Function creada"
  value       = aws_sfn_state_machine.this.arn
}

output "step_function_name" {
  description = "Nombre de la Step Function"
  value       = aws_sfn_state_machine.this.name
}
