### Jewelry Store AI Assistant

# Table of Contents


Project Overview
My Journey
Why I Built This
Features
Architecture
Folder Structure
Installation
Requirements
How the RAG Pipeline Works
Example Questions
Project Evolution
Current System
Future Improvements
Technologies
Lessons Learned



# Project Overview

This project is an AI-powered jewelry store assistant designed to help customers find products and answer store-related questions using the business's own knowledge instead of relying only on the AI model's general knowledge. It follows the Retrieval-Augmented Generation (RAG) approach, where the assistant searches the store's product catalog and FAQ knowledge base, retrieves the most relevant information, and uses it to generate accurate, context-aware responses. By separating business data from the application logic, store owners can update products, prices, or policies without modifying the chatbot's code, making the system easier to maintain and scalable for future growth.

# My Journey

Like many people, I discovered AI agents through YouTube. One day, while scrolling through my feed, I came across a video titled "Create AI Agents and Automations in Minutes." It immediately caught my attention. The video demonstrated tools like n8n and Make, showing how quickly anyone could build an AI agent without writing much code.

It would have been easy to follow that path and build my first AI agent in just a few minutes. Instead, I chose the harder route. I wanted to understand how AI agents actually work under the hood, so I opened VS Code and started building everything from scratch using Python.

My first program was simple—it sent a request to the OpenAI API and returned a response. Although it was basic, it sparked my curiosity. Rather than stopping there, I challenged myself to build an AI agent that could solve a real business problem.

After exploring several ideas, I decided to create an AI assistant for a jewelry store. Throughout this journey, I encountered numerous bugs, design challenges, and architectural decisions. Every obstacle taught me something new, from prompt engineering and Retrieval-Augmented Generation (RAG) to vector databases, semantic search, and software architecture.

This repository represents that journey. It is more than just a coding project—it's a record of my learning process, my problem-solving approach, and my commitment to understanding AI engineering from first principles instead of relying solely on no-code tools.

# Why I Built This

Large Language Models are powerful, but they often answer questions using their own general knowledge. For a business, this creates a major problem because the AI may generate incorrect product information, outdated prices, or completely fabricated answers. A business assistant should always respond using the company's own data, not assumptions.

I built this project to solve that problem by implementing a Retrieval-Augmented Generation (RAG) system. Instead of relying only on the language model, the assistant first searches the store's product catalog and FAQ knowledge base, retrieves the most relevant information, and then uses that information to generate accurate and context-aware responses.

Another goal was to separate business data from application logic. Store owners should be able to update products, prices, or policies without modifying Python code. This makes the system easier to maintain, more scalable, and practical for real-world business use.

# Features


AI-powered customer support for a jewelry store
Retrieval-Augmented Generation (RAG)
Semantic product search using vector embeddings
Multi-collection retrieval (Products & FAQs)
JSON-based knowledge management
Generic and reusable indexing system
Distance threshold filtering for relevant retrieval
Grounded AI responses
One-command re-indexing
Scalable architecture for future knowledge bases


# Architecture

Runtime Flow

text                        Customer
                           │
                           ▼
                      User Question
                           │
                           ▼
                     src/main.py
                           │
                           ▼
                  get_chatbot_response()
                           │
                           ▼
          retrieve_relevant_documents()
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
     jewelry_products            jewelry_faq
       Collection                 Collection
             │                           │
             └─────────────┬─────────────┘
                           ▼
             Distance Threshold Filtering
                           │
                           ▼
                Relevant Documents Only
                           │
                           ▼
                    Prompt Construction
                           │
                           ▼
                    OpenAI GPT-4.1 Mini
                           │
                           ▼
                  Grounded AI Response
                           │
                           ▼
                        Customer

# Indexing Pipeline

The chatbot never reads JSON files directly. Before answering customer questions, all business data is indexed into ChromaDB.

textproducts.json        faq.json
      │                  │
      ▼                  ▼
 load_products()    load_faqs()
      │                  │
      ▼                  ▼
build_product_      build_faq_
document()          document()
      │                  │
      └──────────┬───────┘
                 ▼
         index_collection()
                 │
                 ▼
            ChromaDB
        (Vector Collections)

# Design Decisions


Business data is stored in JSON files instead of Python code.
Products and FAQs are indexed into separate ChromaDB collections for cleaner retrieval.
Documents are converted into natural language before embedding to improve semantic search quality.
Distance threshold filtering prevents irrelevant information from reaching the language model.
The chatbot retrieves relevant context before calling the OpenAI API, following the Retrieval-Augmented Generation (RAG) pattern.
The indexing system is generic and reusable, making it easy to add future collections such as Promotions, Warranty, or Store Policies without changing the core indexing logic.


# Folder Structure

jewelry-rag/
│
├── data/
│   ├── products.json
│   └── faq.json
│
├── notes/
│   └── Personal learning notes and project documentation
│
├── src/
│   ├── chatbot.py
│   ├── indexer.py
│   └── main.py
│
├── tests/
│   └── Future unit and integration tests
│
├── chroma_db/
│   └── Persistent ChromaDB vector database (generated after indexing)
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt

# Directory Explanation

Folder/FilePurposedata/Contains the business knowledge base, including products and FAQs stored in JSON format.notes/My personal learning notes and design decisions documented throughout the project.src/Contains the application's source code, including indexing, retrieval, and chatbot logic.tests/Reserved for future automated tests as the project grows.chroma_db/Persistent vector database generated by ChromaDB after indexing. This folder is ignored by Git and can be recreated at any time..env.exampleExample environment variables required to run the project..gitignoreSpecifies files and folders that should not be tracked by Git.README.mdDocumentation explaining the project, architecture, setup, and usage.requirements.txtLists the Python dependencies required to run the project.

# Installation

1. Clone the Repository

bashgit clone https://github.com/your-username/jewelry-rag.git
cd jewelry-rag

2. Create a Virtual Environment

Windows

bashpython -m venv venv
venv\Scripts\activate

macOS / Linux

bashpython3 -m venv venv
source venv/bin/activate

3. Install Dependencies

bashpip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the project root.

envOPENAI_API_KEY=your_openai_api_key

5. Index the Knowledge Base

Before running the chatbot, build the vector database from the JSON files.

bashpython src/indexer.py

This command:


Reads products.json
Reads faq.json
Converts them into natural language documents
Generates embeddings
Stores them inside ChromaDB


6. Start the Assistant

bashpython src/main.py

You can now ask questions about products or store policies through the terminal.

Example:

Customer:
I'm looking for an engagement ring under $1500.

Assistant:
I recommend the Diamond Engagement Ring...

Requirements


Python 3.11 or later
OpenAI API Key
Internet connection (required for OpenAI API)


# How the RAG Pipeline Works

The assistant follows the Retrieval-Augmented Generation (RAG) workflow to provide accurate, business-specific responses.


User Asks a Question — The customer enters a question through the terminal (e.g., "I'm looking for a gold engagement ring.").
Retrieve Relevant Information — The chatbot performs a semantic search across both ChromaDB collections (Products and FAQ), finding documents that are similar in meaning to the question rather than matching exact keywords.
Filter Irrelevant Results — Every retrieved document has a distance score. Only documents whose distance falls below the configured threshold are kept, preventing unrelated information from reaching the language model.
Build the Prompt — The retrieved documents are combined with clear instructions, so the assistant is given business information first and told to answer using only that information.
Generate the Response — The prompt is sent to OpenAI GPT-4.1 Mini. Because the model receives relevant business context, it produces a grounded, accurate response instead of relying on general knowledge.
Return the Answer — The generated response is returned to the customer through the terminal.


# Why This Approach?

Instead of allowing the language model to answer entirely from its own knowledge, the assistant first retrieves the most relevant business information and then generates the response based on that context. This approach:


Reduces hallucinations
Improves response accuracy
Keeps answers aligned with the business's own data
Allows business owners to update information without changing the chatbot's code


# Example Questions

Product Recommendation

Customer

textI'm looking for an elegant engagement ring under $1500.

Assistant

textI recommend the Diamond Engagement Ring. It is made of 18k Gold with a brilliant-cut diamond, priced at $1200, making it a great choice for proposals and special occasions.

Product Search

Customer

textShow me silver necklaces.

Assistant

textBased on our catalog, the Silver Minimal Necklace is made from stainless steel with a diamond gemstone and is priced at $800.

Store Policy

Customer

textWhat is your return policy?

Assistant

textWe accept returns within 30 days with the original receipt.

Services

Customer

textDo you offer custom engraving?

Assistant

textYes. Custom engraving is available on most gold and silver jewelry pieces.

Unknown Question

Customer

textWho won the FIFA World Cup?

Assistant

textI couldn't find relevant information in the store's knowledge base. Please contact our team for further assistance.

# Project Evolution

This project was not built in a single day. It evolved step by step as I learned more about AI engineering, Retrieval-Augmented Generation (RAG), and software architecture. Every stage solved a limitation discovered in the previous one.

Phase 1 — Basic GPT Chatbot

The project started as a simple Python application that sent user questions directly to the OpenAI API.

Problem


The assistant relied entirely on the language model's general knowledge.
It had no understanding of business-specific products or policies.
Responses could be inaccurate or hallucinated.


Phase 2 — Introducing Retrieval-Augmented Generation (RAG)

To make the assistant business-aware, I integrated ChromaDB as a vector database. Instead of answering from memory, the assistant now:


Stores business knowledge as vector embeddings.
Retrieves the most relevant information.
Uses that information as context before generating a response.


This transformed the chatbot into a Retrieval-Augmented Generation (RAG) system.

Phase 3 — Better Prompt Engineering

Initially, retrieved products were passed directly to the language model. As I learned more about prompt engineering, I redesigned the prompt to:


Clearly define the assistant's role.
Restrict responses to the retrieved business information.
Reduce hallucinations.
Produce more reliable customer responses.


Phase 4 — Separating Data from Code

Originally, products were hardcoded inside Python files. To make the system maintainable, all business data was moved into JSON files. This allows store owners to update products, prices, and information without modifying the application's source code.

Phase 5 — Multiple Knowledge Bases

As the project evolved, I realized that businesses need more than product information. Customers also ask questions about:


Return policies
Store services
Shipping
Warranty
Business information


To support this, I introduced separate ChromaDB collections for Products and FAQs, improving retrieval accuracy while keeping different knowledge sources organized.

Phase 6 — Generic & Scalable Architecture

The indexing system was refactored into reusable functions using higher-order functions. Instead of writing separate indexing logic for every knowledge source, a single generic indexing function can now index Products, FAQs, and future collections such as Promotions, Warranty, or Store Policies. This made the project significantly easier to extend while reducing duplicated code.

Phase 7 — Retrieval Optimization

To improve response quality, I added distance threshold filtering. Only documents that are semantically relevant to the customer's question are included in the prompt, preventing unrelated context from reaching the language model and improving answer accuracy.

# Current System

Today, the assistant is capable of:


Semantic product search
FAQ retrieval
Multi-collection search
Distance-based filtering
Grounded AI responses
JSON-driven business data
Generic and scalable indexing


This project represents my journey from building a simple GPT chatbot to designing a maintainable Retrieval-Augmented Generation (RAG) system following software engineering principles.

# Future Improvements

This project provides a solid foundation for a production-ready AI assistant. In future iterations, I plan to extend its capabilities with the following improvements:


Web Interface — Replace the terminal application with a modern web interface, allowing customers to interact with the assistant through a browser.
FastAPI Backend — Convert the chatbot into a REST API using FastAPI, making it easy to integrate with websites, mobile applications, and automation platforms.
WhatsApp Integration — Connect the assistant to WhatsApp so customers can ask questions directly through messaging.
Admin Dashboard — Develop an admin panel where business owners can add or remove products, update prices, edit FAQs, and upload new business knowledge without modifying JSON files manually.
Additional Knowledge Bases — Expand the system with new ChromaDB collections such as Promotions, Warranty Information, Shipping Policies, Store Locations, and Staff SOPs. The current indexing architecture already supports this with minimal code changes.
Smarter Retrieval — Introduce a lightweight routing mechanism that determines whether a question is about products, FAQs, promotions, or another knowledge source before performing semantic search.
Conversation Memory — Enable short-term conversation memory so the assistant can understand follow-up questions and maintain context across multiple interactions.
Evaluation & Testing — Implement automated evaluation and testing to measure retrieval accuracy, response quality, and overall system performance.
Deployment — Deploy the application to the cloud so it can serve real users through a public endpoint and scale as usage grows.


# Technologies

TechnologyPurposePythonCore programming language used to build the application.OpenAI APIGenerates natural language responses using GPT-4.1 Mini.ChromaDBStores vector embeddings and performs semantic similarity search.Retrieval-Augmented Generation (RAG)Grounds AI responses using retrieved business knowledge before generation.JSONStores business data such as products and FAQs in a structured, editable format.python-dotenvLoads environment variables from the .env file.GitVersion control for tracking project history.GitHubHosts the project and manages source code.

# Project Architecture Summary


AI Model: OpenAI GPT-4.1 Mini
Vector Database: ChromaDB
Knowledge Sources: Products & FAQs
Embedding Storage: Persistent ChromaDB Collections
Programming Language: Python
Development Environment: Visual Studio Code


# Lessons Learned

This project taught me much more than how to build an AI chatbot. It changed the way I think about AI systems and software engineering. Some of my biggest takeaways are:


Data and Logic Should Always Be Separate — Initially, all product information was hardcoded into Python. I learned that application logic and business data should never be tightly coupled. Moving products and FAQs into JSON made the system easier to maintain, update, and scale.
AI Is Only as Good as the Context It Receives — Large Language Models do not automatically know a business's information. A RAG system retrieves the most relevant business knowledge first, allowing the model to generate accurate, grounded responses instead of relying only on its general knowledge.
Embeddings Work Better with Natural Language — Although my data was stored as JSON, I discovered that embedding models understand natural language much better than raw JSON objects. Converting structured data into readable documents significantly improves semantic search quality.
Good Architecture Is More Important Than Writing More Code — Throughout this project, I repeatedly refactored my code instead of simply adding new functions. Creating generic and reusable components made the project cleaner, easier to maintain, and ready for future expansion.
Small Design Decisions Matter — Simple decisions such as separating Products and FAQs into different collections, adding distance threshold filtering, and using higher-order functions made the entire system more reliable and scalable.
Building AI Systems Is About Solving Problems — The most valuable lesson was realizing that building AI applications is not just about calling an API. It is about understanding the problem, designing the right architecture, organizing data effectively, and delivering reliable answers to users.
Learning Happens Through Iteration — This project was built one improvement at a time. Every new feature solved a limitation discovered in the previous version. Instead of aiming for a perfect solution from the beginning, I learned the importance of continuously improving the system through experimentation, debugging, and refactoring.


# Final Reflection

When I started this project, my goal was simply to build an AI chatbot. By the end of this journey, I realized that the chatbot itself was only a small part of the challenge. The real learning came from understanding how AI systems are designed, how software evolves through continuous improvements, and how engineering decisions determine whether a project remains maintainable as it grows. This project is the beginning of my journey toward becoming an AI Engineer capable of building reliable AI solutions for real businesses.