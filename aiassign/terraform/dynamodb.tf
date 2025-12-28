resource "aws_dynamodb_table" "feature_store" {
  name         = "user_feature_store"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "user_id"

  attribute {
    name = "user_id"
    type = "S"
  }
}
