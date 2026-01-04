# mcp_server.py
# ------------------------------------
# MCP-compatible JSON-RPC server
# backed by SQLite database
# ------------------------------------

from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
from typing import Optional, Dict, Any

# ------------------------------------
# CONFIG
# ------------------------------------
DB_PATH = "accounting.db"

app = FastAPI(title="Local DB MCP Server")


# ------------------------------------
# JSON-RPC REQUEST MODEL
# ------------------------------------
class JsonRpcRequest(BaseModel):
    jsonrpc: str
    method: str
    params: Optional[Dict[str, Any]] = {}
    id: int


# ------------------------------------
# JSON-RPC RESPONSE HELPERS
# ------------------------------------
def rpc_response(request_id: int, result: Any):
    return {
        "jsonrpc": "2.0",
        "result": result,
        "id": request_id
    }


def rpc_error(request_id: int, message: str):
    return {
        "jsonrpc": "2.0",
        "error": {
            "message": message
        },
        "id": request_id
    }


# ------------------------------------
# DATABASE HELPER
# ------------------------------------
def get_connection():
    return sqlite3.connect(DB_PATH)


# ------------------------------------
# MCP TOOLS (DATABASE OPERATIONS)
# ------------------------------------

def list_accounts():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name, head FROM accounts")
    rows = cursor.fetchall()

    conn.close()
    return rows


def list_inventory():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT item_name, quantity, unit FROM inventory")
    rows = cursor.fetchall()

    conn.close()
    return rows


def add_transaction(narration: str, amount: float, payment_mode: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO transactions (narration, amount, payment_mode)
        VALUES (?, ?, ?)
        """,
        (narration, amount, payment_mode)
    )

    conn.commit()
    conn.close()

    return "Transaction recorded successfully"


def list_transactions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, narration, debit_account, credit_account, amount
        FROM transactions
        """
    )
    rows = cursor.fetchall()

    conn.close()
    return rows


# ------------------------------------
# MCP ENDPOINT (JSON-RPC)
# ------------------------------------
@app.post("/mcp")
def mcp_handler(request: JsonRpcRequest):
    try:
        if request.jsonrpc != "2.0":
            return rpc_error(request.id, "Invalid JSON-RPC version")

        if request.method == "list_accounts":
            return rpc_response(request.id, list_accounts())

        if request.method == "list_inventory":
            return rpc_response(request.id, list_inventory())

        if request.method == "add_transaction":
            return rpc_response(
                request.id,
                add_transaction(**request.params)
            )

        if request.method == "list_transactions":
            return rpc_response(request.id, list_transactions())

        return rpc_error(request.id, f"Unknown method: {request.method}")

    except Exception as e:
        return rpc_error(request.id, str(e))


# ------------------------------------
# HEALTH CHECK (OPTIONAL)
# ------------------------------------
@app.get("/")
def health():
    return {"status": "MCP Server running"}
