# mcp_server.py
from fastapi import FastAPI, HTTPException, Query
from typing import List
import uvicorn

app = FastAPI(title="MCP Document Server", version="1.0")

# In-memory documents (can later be from DB or files)
DOCUMENTS = {
    "doc1": {
        "id": "doc1",
        "title": "Q4 Financial Report 2024",
        "content": """
        Q4 Financial Report 2024

        Executive Summary:
        Revenue increased by 23% to $45.2M with a net profit of $16.7M.
        Technology division contributed 45% of total revenue.

        Key Points:
        - Expansion into European markets
        - New product launch Q1 2025
        - Partnership with TechCorp
        """,
        "metadata": {"department": "Finance", "classification": "Internal", "date": "2024-12-15"}
    },
    "doc2": {
        "id": "doc2",
        "title": "Employee Handbook 2024",
        "content": """
        Employee Handbook 2024

        Code of Conduct:
        - Respect colleagues and maintain professionalism
        - Maintain confidentiality
        - Follow safety and security policies

        Benefits:
        - Health Insurance
        - 401(k) Match
        - Paid Time Off: 20 days
        """,
        "metadata": {"department": "HR", "classification": "Internal", "date": "2024-01-10"}
    },
    "doc3": {
        "id": "doc3",
        "title": "Product Roadmap 2025",
        "content": """
        Product Roadmap 2025

        Vision: To lead in AI-powered business tools.
        Q1: Launch AI Assistant v2.0
        Q2: Release Enterprise API suite
        Q3: Offer fine-tuning service
        Q4: Launch AI marketplace
        """,
        "metadata": {"department": "Product", "classification": "Internal", "date": "2024-11-20"}
    }
}

@app.get("/documents")
def list_documents():
    """List all available documents."""
    return [{"id": d["id"], "title": d["title"], "metadata": d["metadata"]} for d in DOCUMENTS.values()]

@app.get("/documents/{doc_id}")
def get_document(doc_id: str):
    """Retrieve a document by ID."""
    doc = DOCUMENTS.get(doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@app.get("/search")
def search_documents(q: str = Query(..., description="Keyword to search for")):
    """Search documents by keyword."""
    results = []
    for doc in DOCUMENTS.values():
        if q.lower() in doc["title"].lower() or q.lower() in doc["content"].lower():
            results.append({"id": doc["id"], "title": doc["title"]})
    return results or {"message": f"No documents found matching '{q}'"}

if __name__ == "__main__":
    uvicorn.run("mcp_server:app", host="0.0.0.0", port=8000, reload=True)
