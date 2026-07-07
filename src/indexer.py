import json
import chromadb

# -----------------------------------
# Connect to ChromaDB
# -----------------------------------

client = chromadb.PersistentClient(path="./chroma_db")


# ===================================
# PRODUCTS
# ===================================

def load_products():
    with open("data/products.json", "r") as file:
        return json.load(file)


def build_product_document(product):
    return f"""
Name: {product["name"]}
Category: {product["category"]}
Description: {product["description"]}
Material: {product["material"]}
Gemstone: {product["gemstone"]}
Color: {product["color"]}
Price: ${product["price"]}
Stock: {product["stock"]}
"""


# ===================================
# FAQ
# ===================================

def load_faqs():
    with open("data/faq.json", "r") as file:
        return json.load(file)


def build_faq_document(faq):
    return f"""
Question: {faq["question"]}
Answer: {faq["answer"]}
"""


# ===================================
# Generic Collection Indexer
# ===================================

def index_collection(
    collection_name: str,
    items: list,
    build_document
):
    # Delete old collection
    try:
        client.delete_collection(collection_name)
        print(f"Old '{collection_name}' collection deleted.")
    except:
        print(f"No existing '{collection_name}' collection found.")

    # Create fresh collection
    collection = client.get_or_create_collection(
        name=collection_name
    )

    ids = []
    documents = []

    for item in items:
        ids.append(item["id"])
        documents.append(build_document(item))

    collection.add(
        ids=ids,
        documents=documents
    )

    print(f"{len(items)} items indexed into '{collection_name}'.")


# ===================================
# Products Indexer
# ===================================

def index_products():
    products = load_products()

    index_collection(
        collection_name="jewelry_products",
        items=products,
        build_document=build_product_document
    )


# ===================================
# FAQ Indexer
# ===================================

def index_faqs():
    faqs = load_faqs()

    index_collection(
        collection_name="jewelry_faq",
        items=faqs,
        build_document=build_faq_document
    )


# ===================================
# Main
# ===================================

def main():
    index_products()
    index_faqs()


if __name__ == "__main__":
    main()