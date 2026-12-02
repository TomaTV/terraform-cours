resource "aws_s3_bucket" "Assets" {
  bucket = "${var.app}-${var.env}-assets"
}