from core.packages.controllers import *
from app.database.users import *
import app.schemas.user as schema
import core.docs.user as docs
import app.services.user as services
router = APIRouter(
    prefix="users"
)


# ================= Dociuments and tags ================
auth = docs.Users()



@router.get("/profile" , response_model=schema.UsersMeresponce)
async def get_user_profile (
    db : Annotated[Session , Depends(get_db)] , 
    user : Annotated[User , Depends(get_curent_user)]
) :
    return user



@router.post("/get-phone" , tags=[auth.auth] , summary=auth.auth_summery.get("OTP"))
async def get_phone_for_login (
    db : Annotated[Session , Depends(get_db)] , 
    data : Annotated[schema.SendPhoneDto , Body()]
) :
    return await services.sendOtpService(db , data)


@router.post("/verify-phone" , tags=[auth.auth] , summary=auth.auth_summery.get("verify"))
async def verify_phone (
    db : Annotated[Session , Depends(get_db)] , 
    data : Annotated[schema.VerifyOtpDto , Body()]
) :
    return await services.verifyOtp(db , data)
