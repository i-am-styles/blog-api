from pydantic import BaseModel,EmailStr,field_validator

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

    @field_validator("username", "password")
    @classmethod
    def no_spaces(cls,value: str):
        if " " in value:
            raise ValueError("username or password cannot contain spaces")
        return value

class UserLogin(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls,value: str):
        if " " in value:
            raise ValueError("password cannot contain spaces")
        return value

class BlogCreate(BaseModel):
    title: str
    content: str

    @field_validator("title", "content")
    @classmethod
    def validate_fields(cls, value: str):
        if not value.strip():
            raise ValueError("Field cannot be empty")
        return value


class BlogUpdate(BaseModel):
    title: str
    content: str

    @field_validator("title", "content")
    @classmethod
    def validate_fields(cls, value: str):
        if not value.strip():
            raise ValueError("Field cannot be empty")
        return value