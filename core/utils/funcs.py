import random , string , datetime
from typing import TypeVar, Type, Any
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException , status

def random_code (length : int = 4) -> str :
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars , k=length))


def add_time(hours=0, minutes=0, seconds=0):
    return datetime.datetime.now() + datetime.timedelta(
        hours=hours,
        minutes=minutes,
        seconds=seconds
    )


def now () :
    return datetime.datetime.now()


def rem_time(hours=0, minutes=0, seconds=0):
    return datetime.datetime.now() - datetime.timedelta(
        hours=hours,
        minutes=minutes,
        seconds=seconds
    )

T = TypeVar("T")



T = TypeVar("T")


async def get_or_404(
    db: AsyncSession,
    model: Type[T],
    detail: str = "Resource not found",
    **filters: Any
) -> T:

    query = select(model).filter_by(**filters)
    result = await db.execute(query)

    instance = result.scalars().first()

    if instance is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail
        )

    return instance