from core.packages.schemas import *





class SendPhoneDto (BaseModel) :
    phone : str = Field(max_length=11 , min_length=10)


class VerifyOtpDto (SendPhoneDto) :
    code : str = Field(max_length=10 , min_length=4)

class CreatePeremissionsDto (BaseModel) :
    label : str = Field(max_length=30 , min_length=4)
    code : str = Field(max_length=30 , min_length=4)

    role_id : int | None = Field(default=None,max_length=36 , min_length=36)

class CreateRoleDto (BaseModel) :
    label : str = Field(max_length=30 , min_length=5)
    caption : str | None = Field(default=None , min_length=10 , max_length=120)
    peremission_ids : list[int] | None = Field(default=None , max_length=30 , min_length=1)

    peremissions : list[CreatePeremissionsDto] | None = Field(default=None , max_length=30 , min_length=1)
# -------------------------------- responce models



class UserOut (ById) :
    name : str


class UsersMeresponce (ResponceModel) :
    result : UserOut