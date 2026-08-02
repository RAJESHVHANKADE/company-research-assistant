from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

from app.utils.helpers import success_response, error_response


IMPORTANT_KEYWORDS = [
    "about",
    "company",
    "product",
    "products",
    "service",
    "services",
    "solution",
    "solutions",
    "feature",
    "pricing",
    "contact",
    "industry",
    "platform",
    "technology",
    "ai",
]


IGNORE_KEYWORDS = [
    "login",
    "signin",
    "signup",
    "register",
    "privacy",
    "terms",
    "cookie",
    "career",
    "careers",
    "jobs",
    "blog",
    "news",
    "press",
    "support",
    "help",
    "faq",
    "download",
    "investor",
]


class CrawlerService:
    """
    Service responsible for crawling company websites.
    """


    def __init__(self):

        self.config = CrawlerRunConfig(
            cache_mode="BYPASS",
            word_count_threshold=20,
            page_timeout=30000,
            verbose=False,
        )


    async def crawl_page(
        self,
        url: str
    ) -> dict:
        """
        Crawl a single webpage.
        """

        try:

            async with AsyncWebCrawler() as crawler:

                result = await crawler.arun(
                    url=url,
                    config=self.config,
                )


                if not result.success:

                    return error_response(
                        f"Failed to crawl: {url}"
                    )


                return success_response(
                    {
                        "url": url,
                        "title": result.metadata.get(
                            "title",
                            ""
                        ),
                        "html": result.html,
                        "markdown": result.markdown,
                    }
                )


        except Exception as e:

            return error_response(
                str(e)
            )



    def extract_internal_links(
        self,
        html: str,
        base_url: str
    ) -> list:
        """
        Extract internal links from HTML.
        """

        links = []

        soup = BeautifulSoup(
            html,
            "lxml"
        )


        base_domain = urlparse(
            base_url
        ).netloc


        for tag in soup.find_all(
            "a",
            href=True
        ):

            href = tag["href"]


            absolute_url = urljoin(
                base_url,
                href
            )


            parsed_url = urlparse(
                absolute_url
            )


            if parsed_url.netloc == base_domain:

                clean_url = (
                    f"{parsed_url.scheme}://"
                    f"{parsed_url.netloc}"
                    f"{parsed_url.path}"
                )


                links.append(
                    clean_url
                )


        return list(
            set(links)
        )



    def filter_links(
        self,
        links: list
    ) -> list:
        """
        Filter useful company pages.
        """

        filtered_links = []


        for link in links:

            url = link.lower()


            # Remove unwanted pages
            if any(
                keyword in url
                for keyword in IGNORE_KEYWORDS
            ):
                continue


            # Keep useful pages
            if any(
                keyword in url
                for keyword in IMPORTANT_KEYWORDS
            ):

                filtered_links.append(
                    link
                )


        return list(
            set(filtered_links)
        )
    async def crawl(
        self,
        website: str,
        max_pages: int = 6
    ) -> dict:
        """
        Intelligent website crawling.
        """

        try:

            # Crawl homepage
            homepage_result = await self.crawl_page(
                website
            )


            if not homepage_result["success"]:

                return homepage_result


            homepage = homepage_result["data"]


            pages = [
                {
                    "title": homepage["title"],
                    "url": homepage["url"],
                    "markdown": homepage["markdown"],
                }
            ]


            # Discover links

            links = self.extract_internal_links(
                homepage["html"],
                website
            )


            filtered_links = self.filter_links(
                links
            )


            # Limit pages

            selected_links = filtered_links[:max_pages]


            # Crawl important pages

            for link in selected_links:

                page_result = await self.crawl_page(
                    link
                )


                if page_result["success"]:

                    page = page_result["data"]

                    pages.append(
                        {
                            "title": page["title"],
                            "url": page["url"],
                            "markdown": page["markdown"],
                        }
                    )


            return success_response(
                {
                    "website": website,
                    "pages": pages,
                }
            )


        except Exception as e:

            return error_response(
                str(e)
            )