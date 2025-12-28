import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("user_feature_store")

def lambda_handler(event, context):
    user_id = event["user_id"]
    item = table.get_item(Key={"user_id": user_id})["Item"]

    total_events = float(item["total_events"])
    total_purchases = float(item["total_purchases"])

    score = min((total_purchases * 0.4 + total_events * 0.05) / 10, 1.0)

    return {
        "user_id": user_id,
        "purchase_probability": round(score, 2)
    }
