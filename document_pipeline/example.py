"""Simple document pipeline: ingestion → extraction → evaluation.

Shows schema ownership and evaluation against labeled examples.
"""

from dataclasses import dataclass
from typing import List

@dataclass
class Document:
    id: str
    text: str

@dataclass
class Extraction:
    document_id: str
    parties: List[str]
    amount: float
    covenants: List[str]

def extract(doc: Document) -> Extraction:
    # Simulated extraction with simple rules for demo
    parties = ["Lender", "Borrower"] if "loan" in doc.text.lower() else []
    amount = 1_000_000.0 if "$" in doc.text else 0.0
    covenants = ["Minimum DSCR 1.25"] if "covenant" in doc.text.lower() else []
    return Extraction(doc.id, parties, amount, covenants)

def evaluate(extractions: List[Extraction], labels: List[dict]) -> dict:
    correct = 0
    for ext, label in zip(extractions, labels):
        if ext.amount == label.get("amount"):
            correct += 1
    return {"accuracy": correct / len(extractions) if extractions else 0}

if __name__ == "__main__":
    docs = [
        Document("1", "Loan agreement between Lender and Borrower for $1,000,000 with covenant."),
        Document("2", "Service agreement with no financial terms."),
    ]
    labels = [{"amount": 1_000_000.0}, {"amount": 0.0}]
    extractions = [extract(d) for d in docs]
    score = evaluate(extractions, labels)
    print("Extraction results:", extractions)
    print("Evaluation:", score)
