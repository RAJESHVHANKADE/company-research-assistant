from typing import Any, Optional


def success_response(data: Any):
    """
    Return a standardized success response.
    """
    return {
        "success": True,
        "data": data,
        "error": None,
    }


def error_response(message: str):
    """
    Return a standardized error response.
    """
    return {
        "success": False,
        "data": None,
        "error": message,
    }