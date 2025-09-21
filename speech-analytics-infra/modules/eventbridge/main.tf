resource "aws_cloudwatch_event_rule" "this" {
  name                = "every-20-minutes-trigger"
  description         = "Dispara la Step Function cada 20 minutos"
  schedule_expression = "rate(20 minutes)"
}

resource "aws_cloudwatch_event_target" "this" {
  rule     = aws_cloudwatch_event_rule.this.name
  arn      = var.step_function_arn
  role_arn = var.role_arn
}
