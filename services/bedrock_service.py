
import boto3

from config.settings import (
    AWS_REGION,
    MODEL_ID,
    MAX_TOKENS,
    TEMPERATURE
)

from prompts.system_prompt import SYSTEM_PROMPT

bedrock_client = boto3.client(
    service_name="bedrock-runtime",
    region_name=AWS_REGION
)


def generate_response(history, user_message):
    """
    Envía una pregunta a Amazon Bedrock y devuelve
    la respuesta generada por Nova Lite.

    Parameters:
        history: historial de conversaciones anteriores.
        user_message: pregunta actual del estudiante.

    Returns:
        Respuesta generada por el modelo.
    """

    messages = []

    for message in history:
        messages.append({
            "role": message["role"],
            "content": [
                {"text": message["content"]}
            ]
        })
        
    messages.append({
        "role": "user",
        "content": [
            {"text": user_message}
        ]
    })

    response = bedrock_client.converse(
        modelId=MODEL_ID,

        system=[
            {"text": SYSTEM_PROMPT}
        ],

        messages=messages,

        inferenceConfig={
            "maxTokens": MAX_TOKENS,
            "temperature": TEMPERATURE
        }
    )

    content = response["output"]["message"]["content"]

    answer = "\n".join(
        item["text"]
        for item in content
        if "text" in item
    )

    return answer
