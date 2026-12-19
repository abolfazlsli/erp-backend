from core.packages.schemas import *





class SendPhoneDto (BaseModel) :
    phone : str


class VerifyOtpDto (SendPhoneDto) :
    code : str

# -------------------------------- responce models



class UserOut (ById) :
    name : str


class UsersMeresponce (ResponceModel) :
    result : UserOut