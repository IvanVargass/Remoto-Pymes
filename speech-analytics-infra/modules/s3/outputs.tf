output "bucket_id" {
  value = aws_s3_bucket.bucket_ivr.id
}

output "bucket_arn" {
  value = aws_s3_bucket.bucket_ivr.arn
}

output "bucket_name" {
  value = aws_s3_bucket.bucket_ivr.bucket
}
