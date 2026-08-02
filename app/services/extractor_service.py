import re

from app.utils.helpers import success_response, error_response


class ExtractorService:
    """
    Service responsible for extracting and cleaning
    company information from crawled pages.
    """


    def combine_pages(
        self,
        pages: list
    ) -> str:
        """
        Combine markdown content from all crawled pages.
        """

        try:

            content = []


            for page in pages:

                title = page.get(
                    "title",
                    ""
                )

                markdown = page.get(
                    "markdown",
                    ""
                )


                content.append(
                    f"""
                    Page Title:
                    {title}

                    Content:
                    {markdown}
                    """
                )


            return "\n\n".join(content)


        except Exception:

            return ""



    def clean_content(
        self,
        text: str
    ) -> str:
        """
        Remove unnecessary markdown noise.
        """

        try:

            # Remove multiple spaces
            text = re.sub(
                r"\s+",
                " ",
                text
            )


            # Remove markdown image syntax
            text = re.sub(
                r"!\[.*?\]\(.*?\)",
                "",
                text
            )


            # Remove URLs
            text = re.sub(
                r"https?://\S+",
                "",
                text
            )


            return text.strip()


        except Exception:

            return text



    def extract(
        self,
        crawl_data: dict
    ) -> dict:
        """
        Main extractor function.
        """

        try:

            pages = crawl_data.get(
                "pages",
                []
            )


            combined_text = self.combine_pages(
                pages
            )


            cleaned_text = self.clean_content(
                combined_text
            )


            return success_response(
                {
                    "website": crawl_data.get(
                        "website",
                        ""
                    ),
                    "content": cleaned_text,
                    "pages_count": len(pages),
                }
            )


        except Exception as e:

            return error_response(
                str(e)
            )