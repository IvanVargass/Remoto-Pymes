resource "aws_sfn_state_machine" "this" {
  name     = var.step_function_name
  role_arn = var.role_arn

  definition = <<EOF
{
  "Comment": "Un simple flujo que ejecuta una Lambda",
  "StartAt": "PrimerPaso",
  "States": {
    "PrimerPaso": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:123456789012:function:mi-funcion-lambda",
      "End": true
    }
  }
}
EOF
}
