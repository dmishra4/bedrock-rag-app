import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# AWS Configuration
AWS_REGION = os.getenv("AWS_REGION")
KNOWLEDGE_BASE_ID = os.getenv("KNOWLEDGE_BASE_ID")
MODEL_ID = os.getenv("MODEL_ID")

# print(f"AWS Region       : {AWS_REGION}")
# print(f"Knowledge Base ID: {KNOWLEDGE_BASE_ID}")
# print(f"Model ID         : {MODEL_ID}")

if not AWS_REGION:
    raise ValueError("AWS_REGION is not configured")

if not KNOWLEDGE_BASE_ID:
    raise ValueError("KNOWLEDGE_BASE_ID is not configured")

if not MODEL_ID:
    raise ValueError("MODEL_ID is not configured")