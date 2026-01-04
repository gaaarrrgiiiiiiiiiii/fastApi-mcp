import requests

URL = "http://localhost:8000/mcp"

def call_tool(method, params=None):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params or {},
        "id": 1
    }
    response = requests.post(URL, json=payload)
    return response.json()["result"]

print("Accounts:", call_tool("list_accounts"))
print("Inventory:", call_tool("list_inventory"))

print(
    call_tool("add_transaction", {
        "narration": "Office Rent Paid",
        "amount": 15000,
        "payment_mode": "Bank"
    })
)
