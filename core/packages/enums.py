import enum
from sqlalchemy import Enum


class StatusEnum(str , enum.Enum) :
    active = "active"
    pendding = "pendding"
    blocked = "blocked"