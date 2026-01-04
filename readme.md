📘 MCP + FastAPI + SQLite (Beginner-Friendly Project)

This project demonstrates how to build a local MCP (Model Context Protocol) server using FastAPI, backed by a SQLite database, and how to connect it to a client and an LLM for intelligent tool calling.

The goal is to safely connect natural language inputs to structured database actions, without letting the LLM directly access or manipulate the database.

🧠 What is MCP (Model Context Protocol)?

MCP is a protocol, not a library.

It defines a standard way for AI models (LLMs) to interact with external tools such as:

Databases

APIs

File systems

Business logic

Key ideas of MCP:

Uses JSON-RPC as the communication format

Tools are called by name

Inputs and outputs are structured JSON

LLMs decide what to do, but code decides how to do it

👉 MCP ensures safety, predictability, and control when integrating AI with real systems.

🌐 Why FastAPI is Used

Since MCP is just a protocol, we need a way to:

Accept HTTP requests

Parse JSON

Call Python functions

Return structured responses

FastAPI is used because it:

Creates an HTTP server easily

Automatically validates input data

Is fast, lightweight, and production-ready

Works perfectly with JSON-based protocols like MCP

Role of FastAPI in this project:
Client / LLM
     ↓ (HTTP + JSON-RPC)
 FastAPI Server
     ↓
 Python Tool Functions
     ↓
 SQLite Database


FastAPI acts as the bridge between the outside world and your internal logic.

🗄️ Database (SQLite)

We use SQLite because:

No installation required

Stored as a single .db file

Perfect for local development and learning

Current Tables:

accounts → Asset, Expense, Income, etc.

inventory → Items, quantity, unit

transactions → Recorded financial events

The database is never accessed directly by the LLM.

⚙️ Current Approach (Hardcoded Transaction Logic)

At the moment, the LLM logic is simulated / partially hardcoded.

Example:

If user input contains the keyword "rent"

We manually map it to:

add_transaction

fixed amount

fixed payment mode

Why this approach is used initially:

Easier to understand

Avoids hallucinations

Helps verify MCP + DB wiring

Good for learning and debugging

This step proves that:

LLM → Tool → Database integration works correctly.

🔑 Key Takeaways
1️⃣ Separation of Responsibilities

LLM: Understands language and extracts intent

MCP Client: Calls tools using JSON-RPC

MCP Server: Validates and executes logic

Database: Stores data safely

2️⃣ LLM Never Touches the Database

No SQL generation by the LLM

No DB credentials exposed

All operations go through controlled tools

3️⃣ FastAPI Makes MCP Practical

MCP needs an HTTP server

FastAPI provides validation, routing, and error handling

4️⃣ JSON-RPC Prevents Ambiguity

Every response is either result or error

No guessing, no partial outputs

🤖 Future Enhancements (Planned)
✅ 1. Real LLM Integration (Llama 3 / OpenAI / Gemini)

Use LLMs to extract:

Amounts

Payment modes

Item names

Output strict JSON only

✅ 2. Intelligent Tool Calling

Instead of hardcoded keywords:

LLM decides which tool to call

MCP validates inputs

Tools execute deterministically

✅ 3. Multi-step Conversations

Ask follow-up questions when information is missing

Maintain conversation state outside the LLM

✅ 4. Proper Double-Entry Accounting

Debit/Credit enforcement

Account validation

Automated checks

