# Book 도메인 정의
# TODO
from typing import Optional
from pydantic import BaseModel, field_validator, ValidationError, Field
from datetime import datetime, date
import re

class BookError(Exception):
    def __init__(self, msg):
        self.msg = msg

    def __str__(self):
        return self.msg
class Book(BaseModel):
    no: str
    title: str
    price: int = 0
    published_at: date = Field(..., alias="publishedAt")

    @field_validator("no")
    def no_validator(no: str):
        if not no.strip():
            raise BookError('책 제목은 반드시 입력해야 합니다')

        regex = re.compile(r'^[a-zA-Z]\d{4}$')

        if not regex.fullmatch(no):
            raise BookError('책 번호 형식이 아닙니다!')

        return no.upper()

    @field_validator("title")
    def title_validator(title: str):
        if not title.strip():
            raise BookError('책 제목은 반드시 입력해야 합니다')

        return title

    @field_validator("price")
    def price_validator(price: int):
        if price < 0:
            raise BookError("잘못된 입력입니다")
        return price

    @field_validator("published_at")
    def published_at_validator(published_at: date):
        if published_at is None:
            raise BookError("잘못된 입력입니다")

        return published_at

# ↓동작테스트용 코드
if __name__ == "__main__":
    ...    