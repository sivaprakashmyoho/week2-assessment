from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime, timezone
import os

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")


def insert_order_events():
    client = MongoClient(MONGODB_URI)

    try:
        db = client["week2_assessment"]
        collection = db["order_events"]

        collection.delete_many({})

        events = [
            {
                "order_id": 101,
                "customer_id": 1,
                "amount": 1500,
                "status": "completed",
                "event_type": "order_created",
                "created_at": datetime.now(timezone.utc)
            },
            {
                "order_id": 102,
                "customer_id": 2,
                "amount": 2500,
                "status": "completed",
                "event_type": "order_created",
                "created_at": datetime.now(timezone.utc)
            },
            {
                "order_id": 103,
                "customer_id": 1,
                "amount": 3000,
                "status": "pending",
                "event_type": "order_created",
                "created_at": datetime.now(timezone.utc)
            },
            {
                "order_id": 104,
                "customer_id": 2,
                "amount": 1200,
                "status": "cancelled",
                "event_type": "order_cancelled",
                "created_at": datetime.now(timezone.utc)
            },
            {
                "order_id": 105,
                "customer_id": 1,
                "amount": 1800,
                "status": "completed",
                "event_type": "order_created",
                "created_at": datetime.now(timezone.utc)
            }
        ]

        result = collection.insert_many(events)
        print("Inserted order events:", len(result.inserted_ids))

        # Aggregation
        pipeline = [
            {
                "$group": {
                    "_id": "$status",
                    "total_orders": {"$sum": 1},
                    "total_amount": {"$sum": "$amount"}
                }
            },
            {
                "$sort": {"_id": 1}
            }
        ]

        results = collection.aggregate(pipeline)

        print("\nOrder Aggregation Results:")

        for item in results:
            print(
                "Status:", item["_id"],
                "| Total Orders:", item["total_orders"],
                "| Total Amount:", item["total_amount"]
            )

    finally:
        client.close()


if __name__ == "__main__":
    insert_order_events()