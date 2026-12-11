from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder


class BookmarkNotFoundException(Exception):
    def __init__(self, bookmark_id: int):
        self.bookmark_id = bookmark_id
        self.message = f"Bookmark with id {bookmark_id} not found."
        super().__init__(self.message)


class InvalidBookmarkDataException(Exception):
    def __init__(self, details: str):
        self.details = details
        self.message = f"Invalid bookmark data: {details}"
        super().__init__(self.message)


def handle_validation_error(request: Request, exc: RequestValidationError):
    # Extract errors and format them
    errors = jsonable_encoder(exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": errors},
    )
