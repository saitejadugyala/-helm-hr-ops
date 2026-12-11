from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from backend.models.bookmark import Bookmark, BookmarkCreate, BookmarkUpdate, BookmarkRead
from backend.database import get_db

router = APIRouter(
    prefix="/bookmarks",
    tags=["bookmarks"]
)


def _tags_list_to_string(tags: Optional[List[str]]) -> Optional[str]:
    if tags is None:
        return None
    return ",".join(tags)


def _tags_string_to_list(tags: Optional[str]) -> List[str]:
    if not tags:
        return []
    return tags.split(",")

@router.post("/", response_model=BookmarkRead, status_code=status.HTTP_201_CREATED)
def create_bookmark(bookmark: BookmarkCreate, db: Session = Depends(get_db)) -> BookmarkRead:
    """Create a new bookmark."""
    db_bookmark = Bookmark(**bookmark.dict(exclude={"tags"}))
    db_bookmark.tags = _tags_list_to_string(bookmark.tags)
    db.add(db_bookmark)
    db.commit()
    db.refresh(db_bookmark)
    # Convert tags string to list for response
    result = BookmarkRead.from_orm(db_bookmark)
    result.tags = _tags_string_to_list(db_bookmark.tags)
    return result

@router.get("/", response_model=List[BookmarkRead])
def get_bookmarks(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    url: Optional[str] = Query(None),
    title: Optional[str] = Query(None)
) -> List[BookmarkRead]:
    """Retrieve bookmarks with optional filtering by url or title, and support pagination."""
    query = db.query(Bookmark)
    if url:
        query = query.filter(Bookmark.url.contains(url))
    if title:
        query = query.filter(Bookmark.title.contains(title))
    bookmarks = query.offset(skip).limit(limit).all()
    # Convert each bookmarks.tags from string to list for response
    result = []
    for bm in bookmarks:
        bm_read = BookmarkRead.from_orm(bm)
        bm_read.tags = _tags_string_to_list(bm.tags)
        result.append(bm_read)
    return result

@router.get("/{bookmark_id}", response_model=BookmarkRead)
def get_bookmark_by_id(bookmark_id: int, db: Session = Depends(get_db)) -> BookmarkRead:
    """Retrieve a bookmark by its ID."""
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()
    if not bookmark:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found")
    bookmark_read = BookmarkRead.from_orm(bookmark)
    bookmark_read.tags = _tags_string_to_list(bookmark.tags)
    return bookmark_read

@router.put("/{bookmark_id}", response_model=BookmarkRead)
def update_bookmark(bookmark_id: int, bookmark_update: BookmarkUpdate, db: Session = Depends(get_db)) -> BookmarkRead:
    """Update a bookmark by its ID."""
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()
    if not bookmark:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found")
    update_data = bookmark_update.dict(exclude_unset=True)
    if "tags" in update_data:
        # Convert tags list to string for ORM
        update_data["tags"] = _tags_list_to_string(update_data["tags"])
    for field, value in update_data.items():
        setattr(bookmark, field, value)
    db.commit()
    db.refresh(bookmark)
    bookmark_read = BookmarkRead.from_orm(bookmark)
    bookmark_read.tags = _tags_string_to_list(bookmark.tags)
    return bookmark_read

@router.delete("/{bookmark_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    """Delete a bookmark by its ID."""
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()
    if not bookmark:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found")
    db.delete(bookmark)
    db.commit()
    return None
