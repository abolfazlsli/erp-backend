from fastapi import (
    APIRouter ,
    Query ,
    Body ,
    Depends , 
)
from fastapi.responses import JSONResponse
from core.packages.database import Session , get_db
from core.security.deps import *
from typing import Annotated