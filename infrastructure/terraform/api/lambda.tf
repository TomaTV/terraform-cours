resource "aws_iam_role" "Api" {
  name = "${var.app}-${var.env}-api"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
      Action    = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy_attachment" "Api" {
  role       = aws_iam_role.Api.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Code de départ, remplacé ensuite par deploy.api.py
data "archive_file" "Api" {
  type        = "zip"
  output_path = "${path.module}/tmp/api.zip"

  source {
    filename = "index.mjs"
    content  = "export const handler = async () => ({ statusCode: 200, body: 'api pas encore deployee' })"
  }
}

resource "aws_lambda_function" "Api" {
  function_name    = "${var.app}-${var.env}-api"
  role             = aws_iam_role.Api.arn
  runtime          = "nodejs22.x"
  handler          = "index.handler"
  filename         = data.archive_file.Api.output_path
  source_code_hash = data.archive_file.Api.output_base64sha256

  environment {
    variables = {
      ENV = var.env
    }
  }

  lifecycle {
    ignore_changes = [filename, source_code_hash]
  }
}
