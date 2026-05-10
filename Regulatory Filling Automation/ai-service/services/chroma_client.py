import chromadb
from sentence_transformers import SentenceTransformer
import os

# Load model once at startup
model = SentenceTransformer('all-MiniLM-L6-v2')

# Setup ChromaDB
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="regulatory_docs")

def add_documents(docs):
    """Chunk, embed and store documents in ChromaDB"""
    chunk_size = 500
    overlap = 50
    chunks = []
    ids = []

    for doc_index, doc in enumerate(docs):
        start = 0
        chunk_index = 0
        while start < len(doc):
            chunk = doc[start:start + chunk_size]
            chunks.append(chunk)
            ids.append(f"doc{doc_index}_chunk{chunk_index}")
            start += chunk_size - overlap
            chunk_index += 1

    if chunks:
        embeddings = model.encode(chunks).tolist()
        collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=ids
        )
        print(f"Added {len(chunks)} chunks to ChromaDB")

def query_docs(question, n_results=3):
    """Find most relevant chunks for a question"""
    try:
        question_embedding = model.encode([question]).tolist()
        results = collection.query(
            query_embeddings=question_embedding,
            n_results=n_results
        )
        return results['documents'][0] if results['documents'] else []
    except Exception as e:
        print(f"ChromaDB query error: {e}")
        return []

# Seed with domain knowledge documents
seed_docs = [
    "Regulatory filing compliance requires accurate disclosure of all material information. Companies must file quarterly and annual reports with the relevant regulatory authority.",
    "A compliance violation occurs when a company fails to meet the standards set by regulatory bodies. Violations can result in fines, sanctions, or legal action.",
    "Anti-money laundering regulations require financial institutions to monitor transactions and report suspicious activity to the appropriate authorities.",
    "Data protection regulations such as GDPR require organizations to handle personal data responsibly, obtain consent, and report breaches within 72 hours.",
    "Environmental compliance filings must include accurate emissions data, waste disposal records, and evidence of adherence to environmental standards.",
    "Securities regulations require companies to disclose material events that could affect stock prices. Insider trading is strictly prohibited under these rules.",
    "Tax compliance filings must be submitted by the deadlines set by the tax authority. Late submissions may result in penalties and interest charges.",
    "Employment law compliance requires companies to maintain accurate records of employee hours, wages, and workplace safety incidents.",
    "Healthcare regulatory filings must comply with HIPAA standards, ensuring patient data is protected and only shared with authorized parties.",
    "Import and export compliance requires businesses to obtain the necessary licenses and declare all goods accurately to customs authorities."
]

add_documents(seed_docs)
print("ChromaDB RAG pipeline ready!")