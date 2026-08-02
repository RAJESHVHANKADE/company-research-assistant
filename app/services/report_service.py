from app.services.search_service import SearchService
from app.services.crawler_service import CrawlerService
from app.services.extractor_service import ExtractorService
from app.services.ai_service import AIService
from app.services.competitor_service import CompetitorService
from app.services.pdf_service import PDFService

from app.utils.helpers import (
    success_response,
    error_response,
)


class ReportService:
    """
    Main workflow orchestrator for company research.
    """


    def __init__(self):

        self.search_service = SearchService()

        self.crawler_service = CrawlerService()

        self.extractor_service = ExtractorService()

        self.ai_service = AIService()

        self.competitor_service = CompetitorService()

        self.pdf_service = PDFService()



    async def generate_report(
        self,
        query: str
    ) -> dict:
        """
        Complete company research workflow.
        """

        try:

            # ---------------------------------
            # 1. Identify Company Website
            # ---------------------------------

            if self.search_service.is_url(query):

                website = query

            else:

                website = (
                    self.search_service
                    .get_official_website(query)
                )


            if not website:

                return error_response(
                    "Unable to find company website"
                )



            # ---------------------------------
            # 2. Crawl Website
            # ---------------------------------

            crawl_result = await (
                self.crawler_service
                .crawl(
                    website,
                    max_pages=6
                )
            )


            if not crawl_result["success"]:

                return crawl_result



            # IMPORTANT:
            # Pass complete crawl data
            # Not only pages list

            crawl_data = crawl_result["data"]



            # ---------------------------------
            # 3. Extract Website Content
            # ---------------------------------

            extracted_result = (
                self.extractor_service
                .extract(
                    crawl_data
                )
            )


            if not extracted_result["success"]:

                return extracted_result



            company_content = (
                extracted_result["data"]["content"]
            )



            # ---------------------------------
            # 4. AI Analysis
            # ---------------------------------

            ai_result = (
                self.ai_service
                .analyze_company(
                    company_content
                )
            )


            if not ai_result["success"]:

                return ai_result



            company_analysis = (
                ai_result["data"]
            )



            # ---------------------------------
            # 5. Competitor Research
            # ---------------------------------

            competitor_result = (
                self.competitor_service
                .search_competitors(
                    company_name=query,
                    industry="Technology",
                    products=
                    company_analysis.get(
                        "products_services",
                        []
                    ),
                    limit=5
                )
            )


            competitors = []


            if competitor_result["success"]:

                competitors = (
                    competitor_result["data"]
                    .get(
                        "competitors",
                        []
                    )
                )



            # ---------------------------------
            # 6. Generate PDF
            # ---------------------------------

            pdf_result = (
                self.pdf_service
                .generate_report(
                    company_analysis,
                    competitors
                )
            )


            pdf_path = None


            if pdf_result["success"]:

                pdf_path = (
                    pdf_result["data"]
                    .get(
                        "file_path"
                    )
                )



            # ---------------------------------
            # Final Response
            # ---------------------------------

            return success_response(
                {
                    "company_name": query,

                    "website": website,

                    "company_analysis":
                        company_analysis,

                    "competitors":
                        competitors,

                    "pdf":
                        pdf_path
                }
            )


        except Exception as e:

            return error_response(
                str(e)
            )