from fastapi.testclient import TestClient
from unittest.mock import patch

from backend.main import app

client = TestClient(app)

with patch(
    "backend.main.handle_customer_message",
    side_effect=Exception("Simulated failure")
):
    response = client.post(
        "/chat",
        json={"message": "Hello"}
    )

print("Status:", response.status_code)
print("Response:", response.json())