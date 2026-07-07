import os

import chromadb
from dotenv import load_dotenv
from openai import OpenAI

# -----------------------------------
# Load Environment Variables
# -----------------------------------

load_dotenv()

# -----------------------------------
# Clients
# -----------------------------------

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

chroma_client = chromadb.PersistentClient(path="./chroma_db")

products_collection = chroma_client.get_or_create_collection(
    name="jewelry_products"
)

faq_collection = chroma_client.get_or_create_collection(
    name="jewelry_faq"
)

# -----------------------------------
# Configuration
# -----------------------------------

DISTANCE_THRESHOLD = 1.4

FALLBACK_RESPONSE = (
    "I couldn't find any relevant information. "
    "Please contact our team for further assistance."
)

# -----------------------------------
# Retrieve Relevant Documents
# -----------------------------------

def retrieve_relevant_documents(
    question: str,
    n_results: int = 3
) -> list[str]:

    product_results = products_collection.query(
        query_texts=[question],
        n_results=n_results,
        include=["documents", "distances"]
    )

    faq_results = faq_collection.query(
        query_texts=[question],
        n_results=n_results,
        include=["documents", "distances"]
    )

    relevant_documents = []

    for document, distance in zip(
        product_results["documents"][0],
        product_results["distances"][0]
    ):
        if distance < DISTANCE_THRESHOLD:
            relevant_documents.append(document)

    for document, distance in zip(
        faq_results["documents"][0],
        faq_results["distances"][0]
    ):
        if distance < DISTANCE_THRESHOLD:
            relevant_documents.append(document)

    return relevant_documents


# -----------------------------------
# Prompt Builder
# -----------------------------------

def build_prompt(
    question: str,
    documents: list[str]
) -> str:

    context = "\n\n".join(documents)

    return f"""
You are a helpful assistant for a jewelry store.

Use ONLY the information below.

If the answer cannot be found in the provided information,
politely tell the customer.

Store Information:

{context}

Customer Question:

{question}
"""


# -----------------------------------
# Chatbot
# -----------------------------------

def get_chatbot_response(question: str) -> str:

    documents = retrieve_relevant_documents(question)

    if not documents:
        return FALLBACK_RESPONSE

    prompt = build_prompt(question, documents)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content