from dotenv import load_dotenv
import os


load_dotenv()


OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY"
)

SERPER_API_KEY = os.getenv(
    "SERPER_API_KEY"
)

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)


OPENROUTER_BASE_URL = (
    "https://openrouter.ai/api/v1"
)


SERPER_BASE_URL = (
    "https://google.serper.dev/search"
)


OPENROUTER_MODEL = os.getenv(
    "OPENROUTER_MODEL",
    "google/gemini-2.5-flash"
)