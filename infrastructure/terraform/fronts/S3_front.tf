resource "aws_s3_bucket" "Front" {
  bucket = "${var.app}-${var.env}-front"
}

resource "aws_s3_bucket_website_configuration" "Front" {
  bucket = aws_s3_bucket.Front.id

  index_document {
    suffix = "index.html"
  }

  error_document {
    key = "404.html"
  }
}

resource "aws_s3_bucket_public_access_block" "Front" {
  bucket = aws_s3_bucket.Front.id

  block_public_acls       = false
  block_public_policy     = false
  ignore_public_acls      = false
  restrict_public_buckets = false
}

resource "aws_s3_bucket_policy" "Front" {
  bucket     = aws_s3_bucket.Front.id
  depends_on = [aws_s3_bucket_public_access_block.Front]

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = "*"
      Action    = "s3:GetObject"
      Resource  = "${aws_s3_bucket.Front.arn}/*"
    }]
  })
}

output "front_url" {
  value = "http://${aws_s3_bucket_website_configuration.Front.website_endpoint}"
}
