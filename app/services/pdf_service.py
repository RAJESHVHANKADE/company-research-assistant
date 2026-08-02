import os
from datetime import datetime

from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from reportlab.lib.styles import getSampleStyleSheet

from app.utils.helpers import (
    success_response,
    error_response,
)


class PDFService:
    """
    Service responsible for generating
    company research PDF reports.
    """


    def __init__(self):

        self.output_dir = (
            "output/reports"
        )


        os.makedirs(
            self.output_dir,
            exist_ok=True
        )



    def generate_report(
        self,
        company_data: dict,
        competitor_data: list,
        filename: str = "company_report.pdf"
    ) -> dict:
        """
        Generate PDF report.
        """


        try:

            filepath = os.path.join(
                self.output_dir,
                filename
            )


            document = SimpleDocTemplate(
                filepath,
                pagesize=letter,
            )


            styles = getSampleStyleSheet()


            content = []


            # Title

            content.append(
                Paragraph(
                    "AI Company Research Report",
                    styles["Title"]
                )
            )


            content.append(
                Spacer(
                    1,
                    20
                )
            )


            content.append(
                Paragraph(
                    f"Generated: {datetime.now()}",
                    styles["Normal"]
                )
            )


            content.append(
                Spacer(
                    1,
                    20
                )
            )


            # Company Summary

            content.append(
                Paragraph(
                    "Company Summary",
                    styles["Heading2"]
                )
            )


            summary = company_data.get(
                "company_summary",
                "Not available"
            )


            content.append(
                Paragraph(
                    summary,
                    styles["BodyText"]
                )
            )


            content.append(
                Spacer(
                    1,
                    15
                )
            )



            # Products

            content.append(
                Paragraph(
                    "Products / Services",
                    styles["Heading2"]
                )
            )


            products = company_data.get(
                "products_services",
                []
            )


            for product in products:

                content.append(
                    Paragraph(
                        f"• {product}",
                        styles["BodyText"]
                    )
                )


            content.append(
                Spacer(
                    1,
                    15
                )
            )



            # Pain Points

            content.append(
                Paragraph(
                    "AI Generated Pain Points",
                    styles["Heading2"]
                )
            )


            pain_points = company_data.get(
                "pain_points",
                []
            )


            for point in pain_points:

                content.append(
                    Paragraph(
                        f"• {point}",
                        styles["BodyText"]
                    )
                )


            content.append(
                Spacer(
                    1,
                    20
                )
            )



            # Competitors

            content.append(
                Paragraph(
                    "Competitor Analysis",
                    styles["Heading2"]
                )
            )


            table_data = [
                [
                    "Company Name",
                    "Website"
                ]
            ]


            for competitor in competitor_data:

                table_data.append(
                    [
                        competitor.get(
                            "name",
                            ""
                        ),

                        competitor.get(
                            "website",
                            ""
                        )
                    ]
                )


            table = Table(
                table_data,
                repeatRows=1
            )


            table.setStyle(
                TableStyle(
                    [
                        (
                            "GRID",
                            (0,0),
                            (-1,-1),
                            0.5,
                            None
                        )
                    ]
                )
            )


            content.append(
                table
            )


            document.build(
                content
            )


            return success_response(
                {
                    "file_path": filepath
                }
            )


        except Exception as e:

            return error_response(
                str(e)
            )