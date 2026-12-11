from urllib.parse import urlparse

from fastapi import HTTPException, status


def validate_bookmark_url(url: str) -> None:
    """
    Validate the format of the bookmark URL.

    Args:
        url (str): The URL string to validate.

    Raises:
        HTTPException: If the URL is invalid.
    """
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid URL format for bookmark."
        )


def validate_bookmark_fields(title: str, url: str) -> None:
    """
    Validate the bookmark fields for integrity.

    Args:
        title (str): The title of the bookmark.
        url (str): The URL of the bookmark.

    Raises:
        HTTPException: If validation fails for any field.
    """
    if not title or not title.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Bookmark title cannot be empty."
        )

    validate_bookmark_url(url)
