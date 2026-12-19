from core.packages.controllers import *



router = APIRouter(
    prefix="/admin" , dependencies=Depends
)