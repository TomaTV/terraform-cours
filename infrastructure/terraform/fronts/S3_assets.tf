resource "aws_s3_bucket" "Assets" {
  bucket = "${var.app}-${var.env}-assets"
}

resource "aws_s3_bucket_ownership_controls" "Assets" {
  bucket = aws_s3_bucket.Assets.id

  rule {
    object_ownership = "BucketOwnerPreferred"
  }
}

resource "aws_s3_bucket_public_access_block" "Assets" {
  bucket = aws_s3_bucket.Assets.id

  block_public_acls       = false
  block_public_policy     = false
  ignore_public_acls      = false
  restrict_public_buckets = false
}
