resource "aws_s3_bucket" "bucket_ivr" {
  bucket        = var.bucket_name
  force_destroy = var.force_destroy

  tags = merge({ Name = var.bucket_name }, var.tags)
}

resource "aws_s3_bucket_versioning" "bucket_ivr" {
  bucket = aws_s3_bucket.bucket_ivr.id

  versioning_configuration {
    status = var.versioning ? "Enabled" : "Suspended"
  }
}

resource "aws_s3_bucket_public_access_block" "bucket_ivr" {
  bucket = aws_s3_bucket.bucket_ivr.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "bucket_ivr" {
  bucket = aws_s3_bucket.bucket_ivr.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}
