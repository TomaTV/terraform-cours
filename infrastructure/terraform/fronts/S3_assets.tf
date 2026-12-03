resource "aws_s3_bucket" "Assets" {
  bucket = "${var.app}-${var.env}-assets"
}

resource "aws_s3_object" "Logo" {
  bucket       = aws_s3_bucket.Assets.id
  key          = "logo.png"
  source       = "${path.module}/../../../code/assets/logo.png"
  source_hash  = filemd5("${path.module}/../../../code/assets/logo.png")
  content_type = "image/png"
}
