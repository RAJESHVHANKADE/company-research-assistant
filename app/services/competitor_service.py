from urllib.parse import urlparse

import requests

from app.config import (
    SERPER_API_KEY,
    SERPER_BASE_URL,
)

from app.utils.helpers import (
    success_response,
    error_response,
)


BLOCKED_DOMAINS = [
    "linkedin.com",
    "wikipedia.org",
    "facebook.com",
    "twitter.com",
    "x.com",
    "youtube.com",
    "instagram.com",
    "reddit.com",
    "investopedia.com",
    "gartner.com",
    "quora.com",
    "g2.com",
]


class CompetitorService:
    """
    Competitor research using Serper.
    """


    def __init__(self):

        self.headers = {
            "X-API-KEY": SERPER_API_KEY,
            "Content-Type": "application/json",
        }



    def search_google(
        self,
        query: str
    ) -> dict:

        response = requests.post(
            SERPER_BASE_URL,
            headers=self.headers,
            json={
                "q": query
            },
            timeout=30,
        )

        response.raise_for_status()

        return response.json()



    def find_company_website(
        self,
        company_name: str
    ) -> str:
        """
        Find official website.
        """

        try:

            data = self.search_google(
                f"{company_name} official website"
            )


            results = data.get(
                "organic",
                []
            )


            if results:

                return results[0].get(
                    "link",
                    ""
                )


        except:

            pass


        return ""



    def search_competitors(
        self,
        company_name: str,
        industry: str = "",
        products: list = None,
        limit: int = 5
    ) -> dict:


        try:

            query = (
                f"{company_name} competitors "
                f"{industry}"
            )


            data = self.search_google(
                query
            )


            competitors = []


            # Extract companies from snippets

            text = ""


            for item in data.get(
                "organic",
                []
            ):

                text += " "

                text += item.get(
                    "snippet",
                    ""
                )


            possible_companies = [
                "Amazon",
                "Google",
                "IBM",
                "Oracle",
                "Apple",
                "SAP",
                "Salesforce",
                "NVIDIA",
            ]


            for company in possible_companies:


                if company.lower() in text.lower():

                    website = self.find_company_website(
                        company
                    )


                    competitors.append(
                        {
                            "name": company,
                            "website": website
                        }
                    )


                if len(competitors) >= limit:

                    break



            return success_response(
                {
                    "query": query,
                    "competitors": competitors
                }
            )


        except Exception as e:

            return error_response(
                str(e)
            )