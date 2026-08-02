import json
import os

from openai import OpenAI

from app.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    OPENROUTER_MODEL,
)

from app.utils.helpers import (
    success_response,
    error_response,
)


class AIService:
    """
    Service responsible for AI analysis using OpenRouter.
    """


    def __init__(self):

        self.client = OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url=OPENROUTER_BASE_URL,
        )


        self.model = OPENROUTER_MODEL



    def load_prompt(
        self,
        filename: str
    ) -> str:
        """
        Load prompt template file.
        """

        try:

            path = os.path.join(
                "app",
                "prompts",
                filename
            )


            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                return file.read()


        except Exception as e:

            raise Exception(
                f"Prompt loading failed: {str(e)}"
            )



    def analyze_company(
        self,
        company_content: str
    ) -> dict:
        """
        Generate company analysis using OpenRouter.
        """

        try:

            prompt_template = self.load_prompt(
                "company_analysis.txt"
            )


            prompt = prompt_template.replace(
                "{company_content}",
                company_content[:30000]
            )


            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=2000,
            )


            ai_response = (
                response
                .choices[0]
                .message
                .content
            )


            # Remove markdown JSON block if returned

            ai_response = (
                ai_response
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )


            result = json.loads(
                ai_response
            )


            return success_response(
                result
            )


        except Exception as e:

            return error_response(
                str(e)
            )