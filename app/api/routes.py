from fastapi import APIRouter, HTTPException

from app.models.request import ResearchRequest
from app.models.response import ResearchResponse

from app.services.report_service import ReportService


router = APIRouter()


report_service = ReportService()



@router.post(
    "/research",
    response_model=ResearchResponse
)
async def research_company(
    request: ResearchRequest
):

    try:

        result = await report_service.generate_report(
            request.query
        )


        if not result["success"]:

            raise HTTPException(
                status_code=400,
                detail=result["error"]
            )


        data = result["data"]


        return ResearchResponse(
            success=True,

            message="Research completed successfully.",

            company_name=data.get(
                "company_name",
                request.query
            ),

            report=data
        )


    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )