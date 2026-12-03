resource "aws_apigatewayv2_api" "Api" {
  name          = "${var.app}-${var.env}-api"
  protocol_type = "HTTP"
  target        = aws_lambda_function.Api.arn
}

resource "aws_lambda_permission" "Api" {
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.Api.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_apigatewayv2_api.Api.execution_arn}/*/*"
}

output "api_url" {
  value = aws_apigatewayv2_api.Api.api_endpoint
}
