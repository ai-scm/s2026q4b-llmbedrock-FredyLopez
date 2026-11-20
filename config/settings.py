
import os
from dotenv import load_dotenv

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

MODEL_ID = os.getenv("MODEL_ID")

MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1000"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.5"))

if not os.getenv("AWS_BEARER_TOKEN_BEDROCK"):
    raise ValueError(
        "No se encontró AWS_BEARER_TOKEN_BEDROCK. "
        "Verifica tu archivo .env"
    )

if not MODEL_ID:
    raise ValueError(
        "No se encontró MODEL_ID. "
        "Verifica tu archivo .env"
    )
