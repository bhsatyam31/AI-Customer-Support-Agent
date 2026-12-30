
import json
import os
import time

from dotenv import load_dotenv
from groq import Groq
from groq import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)
from pydantic import ValidationError


MODEL_NAME = "openai/gpt-oss-20b"
MAX_COMPLETION_TOKENS = 300
MAX_RETRIES = 2

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=0
)


def send_request(prompt, structured=False):
    """Send an API request with limited retries."""

    for attempt in range(MAX_RETRIES + 1):
        try:
            print(f"[LLM] Request attempt {attempt + 1}")

            request_args = {
                "model": MODEL_NAME,
                "messages": [{"role": "user", "content": prompt}],
                "max_completion_tokens": MAX_COMPLETION_TOKENS,
            }

            if structured:
                request_args["response_format"] = {"type": "json_object"}

            response = client.chat.completions.create(**request_args)

            print("[LLM] Response received successfully.")
            return response.choices[0].message.content

        except AuthenticationError:
         print("[LLM ERROR] Authentication failed. Check API key.")
         raise LLMRequestError("Authentication failed")

        except RateLimitError:
            error_message = "API rate limit exceeded."

        except APIConnectionError:
            error_message = "Could not connect to Groq API."

        except APIStatusError as error:
            if error.status_code >= 500:
                error_message = f"Groq server error: {error.status_code}"
            else:
                print(f"[LLM ERROR] Groq API returned status: {error.status_code}")
                return None

        except Exception as error:
            print(f"[LLM ERROR] Unexpected error: {type(error).__name__}")
            return None

        print(f"[LLM ERROR] {error_message}")

        if attempt < MAX_RETRIES:
            wait_time = 2 ** attempt
            print(f"[LLM] Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
        else:
         print("[LLM ERROR] Maximum retries reached.")
         raise LLMRequestError(error_message)


def chat(prompt):
    """Send a normal text request."""
    return send_request(prompt)


def chat_structured(prompt, response_schema):
    """Send a structured request and validate its JSON response."""

    content = send_request(prompt, structured=True)

    if content is None:
        return None

    try:
        data = json.loads(content)
        result = response_schema(**data)

        print("[LLM] Structured response validated successfully.")
        return result

    except (json.JSONDecodeError, ValidationError) as error:
        print(f"[LLM ERROR] Invalid structured response: {error}")
        return None

class LLMRequestError(Exception):
    """Raised when an LLM request fails after handling retries."""
    pass