# 🤖 AWS Bedrock RAG Application

A simple Retrieval-Augmented Generation (RAG) application built using **Amazon Bedrock Knowledge Base**, **Amazon S3**, **Amazon Nova Lite**, and **Streamlit**.

The application allows users to ask questions about documents stored in an Amazon Bedrock Knowledge Base and receive AI-generated responses based on the uploaded documents.

---

## 🚀 Features

- Amazon Bedrock Knowledge Base integration
- Retrieval-Augmented Generation (RAG)
- Amazon Nova Lite Foundation Model
- Streamlit Chat Interface
- Environment variable configuration
- Modular project structure
- Ready for AWS EC2 deployment

---

## 🏗️ Architecture

```
                 +-----------------------+
                 |   Streamlit Web App   |
                 +-----------+-----------+
                             |
                             |
                    User Question
                             |
                             |
                +------------v------------+
                |   Bedrock Runtime API   |
                +------------+------------+
                             |
                             |
                  Retrieve Knowledge
                             |
                             |
               +-------------v-------------+
               | Amazon Bedrock Knowledge  |
               |          Base             |
               +-------------+-------------+
                             |
                             |
                      Vector Search
                             |
                             |
                 +-----------v-----------+
                 | OpenSearch Serverless |
                 +-----------+-----------+
                             |
                             |
                    Document Chunks
                             |
                             |
                    Amazon S3 Bucket
```

---

## 📂 Project Structure

```
3_bedrock-rag-app/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   └── bedrock_client.py
│
├── assets/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Technologies Used

- Python 3.x
- Streamlit
- Boto3
- Amazon Bedrock
- Amazon Bedrock Knowledge Base
- Amazon S3
- Amazon Nova Lite
- OpenSearch Serverless

---

## 📦 Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into project

```bash
cd 3_bedrock-rag-app
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file.

```text
AWS_REGION=us-east-1

KNOWLEDGE_BASE_ID=YOUR_KNOWLEDGE_BASE_ID

MODEL_ID=amazon.nova-lite-v1:0
```

---

## ▶️ Run Application

```bash
streamlit run app/main.py
```

Application will open at

```
http://localhost:8501
```

---

## 💬 Example Questions

- What is Amazon Bedrock?
- What is Retrieval Augmented Generation?
- Explain chunking.
- What are embeddings?
- What is OpenSearch Serverless?
- What is MT103?
- What are the benefits of Amazon Bedrock?

---

## 📸 Application Screenshot

Add screenshots inside the **assets** folder.

Example

```
assets/home.png

assets/chat.png
```

---

## 🔐 AWS Services Used

- Amazon Bedrock
- Amazon Bedrock Knowledge Base
- Amazon Nova Lite
- Amazon S3
- OpenSearch Serverless
- IAM

---

## 📚 Learning Objectives

This project demonstrates

- Building a RAG application
- Knowledge Base integration
- Foundation Model inference
- Semantic Search
- Streamlit UI development
- AWS SDK (Boto3)
- Environment variable management

---

## 👨‍💻 Author

**Deepak Kumar**

Automation & AI Engineering Leader

Specializing in

- Generative AI
- AWS Bedrock
- AI Agents
- LangGraph
- Test Automation
- RAG Applications

---

## ⭐ Future Enhancements

- Conversation History
- Source Citations
- Multi-document Support
- Authentication
- File Upload
- Chat Memory
- EC2 Deployment
- Docker Support
- CI/CD Pipeline