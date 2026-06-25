import boto3

from config import (
    AWS_REGION,
    KNOWLEDGE_BASE_ID,
    MODEL_ID
)

# Create Bedrock Agent Runtime Client
bedrock_agent = boto3.client(
    service_name="bedrock-agent-runtime",
    region_name=AWS_REGION
)

#print("Bedrock client created successfully.")


def ask_knowledge_base(user_query):
    try:
        response = bedrock_agent.retrieve_and_generate(
            input={"text": user_query},
            retrieveAndGenerateConfiguration={
                "type": "KNOWLEDGE_BASE",
                "knowledgeBaseConfiguration": {
                    "knowledgeBaseId": KNOWLEDGE_BASE_ID,
                    "modelArn": MODEL_ID
                }
            }
        )
        return response["output"]["text"]  

    except Exception as e:
        return f"Error: {str(e)}"
