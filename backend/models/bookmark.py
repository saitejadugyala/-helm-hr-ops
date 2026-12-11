from typing import List, Optional
from datetime import datetime

from pydantic import BaseModel, HttpUrl, Field
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Bookmark(Base):
    __tablename__ = "bookmarks"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String(2048), nullable=False, unique=True, index=True)
    title = Column(String(512), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    tags = Column(String(1024), nullable=True)  # Comma separated tags

    def __repr__(self):
        return f"<Bookmark(id={self.id}, url={self.url}, title={self.title})>"

    def get_tags_list(self) -> List[str]:
        if self.tags:
            return [tag.strip() for tag in self.tags.split(",") if tag.strip() != ""]
        return []

    def set_tags_list(self, tags_list: Optional[List[str]]):
        if tags_list:
            self.tags = ",".join([tag.strip() for tag in tags_list if tag.strip() != ""])
        else:
            self.tags = None


class BookmarkBase(BaseModel):
    url: HttpUrl = Field(..., description="The URL of the bookmark")
    title: str = Field(..., max_length=512, description="Title of the bookmark")
    description: Optional[str] = Field(None, description="Optional description of the bookmark")
    tags: Optional[List[str]] = Field(default_factory=list, description="Optional list of tags")

    class Config:
        orm_mode = True


class BookmarkCreate(BookmarkBase):
    pass


class BookmarkUpdate(BaseModel):
    url: Optional[HttpUrl] = Field(None, description="The URL of the bookmark")
    title: Optional[str] = Field(None, max_length=512, description="Title of the bookmark")
    description: Optional[str] = Field(None, description="Optional description of the bookmark")
    tags: Optional[List[str]] = Field(None, description="Optional list of tags")

    class Config:
        orm_mode = True


class BookmarkRead(BookmarkBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

    @classmethod
    def from_orm(cls, obj):
        # Override to convert tags string to list
        data = obj.__dict__.copy()
        tags_str = data.get('tags')
        if tags_str and isinstance(tags_str, str):
            data['tags'] = [tag.strip() for tag in tags_str.split(",") if tag.strip() != ""]
        else:
            data['tags'] = []
        return super().parse_obj(data)
