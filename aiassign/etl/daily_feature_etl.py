import boto3, pandas as pd
from decimal import Decimal

s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")

BUCKET = "navyasri-ml-feature-store"
KEY = "ecommerce_clickstream_transactions.csv"
TABLE = "user_feature_store"

def main():
    obj = s3.get_object(Bucket=BUCKET, Key=KEY)
    df = pd.read_csv(obj["Body"])

    features = df.groupby("user_id").agg(
        total_events=("event_type", "count"),
        total_purchases=("event_type", lambda x: (x == "purchase").sum())
    ).reset_index()

    table = dynamodb.Table(TABLE)

    for _, r in features.iterrows():
        table.put_item(Item={
            "user_id": str(r["user_id"]),
            "total_events": Decimal(str(r["total_events"])),
            "total_purchases": Decimal(str(r["total_purchases"]))
        })

    print("ETL completed")

if __name__ == "__main__":
    main()
