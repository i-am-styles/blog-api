from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,relationship
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(unique=True,nullable=False)
    hashed_password: Mapped[str] = mapped_column(nullable=False)
    blogs: Mapped[list["Blog"]] = relationship(
        "Blog",
        back_populates="user",
        cascade="all, delete-orphan"
    )

class Blog(Base):
    __tablename__ = "blogs"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(nullable=False)
    image: Mapped[str | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow
    )
    updated_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    user: Mapped["User"] = relationship(
        "User",
        back_populates="blogs"
    )
