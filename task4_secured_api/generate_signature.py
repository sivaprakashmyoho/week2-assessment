
import hmac
import hashlib

secret = "task4_webhook_secret_67890"

body = b'''{
  "order_id": 101,
  "status": "completed",
  "amount": 2500
}'''

signature = hmac.new(
    secret.encode("utf-8"),
    body,
    hashlib.sha256
).hexdigest()

print("Generated Signature:")
print(signature)
