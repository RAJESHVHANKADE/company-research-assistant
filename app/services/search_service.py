import re
import requests

from app.config import SERPER_API_KEY, SERPER_BASE_URL


class SearchService:
    def __init__(self):
        self.url = SERPER_BASE_URL
        self.headers = {
            "X-API-KEY": SERPER_API_KEY,
            "Content-Type": "application/json",
        }

    def is_url(self, query: str) -> bool:
        """
        Check whether the input is a website URL.
        """
        pattern = re.compile(
            r"^(https?:\/\/)?([\w\-]+\.)+[a-zA-Z]{2,}(/.*)?$"
        )
        return bool(pattern.match(query.strip()))

    def search(self, query: str) -> dict:
        """
        Perform a Serper search.
        """
        response = requests.post(
            self.url,
            headers=self.headers,
            json={"q": query},
            timeout=20,
        )

        response.raise_for_status()

        return response.json()

    def get_official_website(self, query: str) -> str:
        """
        Return official company website.
        """

        # User already entered website
        if self.is_url(query):
            if query.startswith("http"):
                return query
            return f"https://{query}"

        result = self.search(query)

        organic = result.get("organic", [])

        if not organic:
            return ""

        return organic[0].get("link", "")

    def search_company_info(self, query: str) -> dict:
        """
        Search company information.
        """
        return self.search(query)

    def search_competitors(self, company_name: str) -> dict:
        """
        Search competitor companies.
        """
        return self.search(
            f"{company_name} competitors"
        )