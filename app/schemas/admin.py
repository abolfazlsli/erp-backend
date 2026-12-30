from core.packages.schemas import *

class CreateRoleDto (BaseModel) :
    label : str = Field(max_length=30 , min_length=5)
    caption : str | None = Field(default=None , max_length=100 , min_length=30)
    

class LoginAdminDto (BaseModel) :
    username : str = Field(max_length=30 , min_length=5)
    password : str = Field(max_length=30 , min_length=8)



class CreateContractClause (BaseModel) :
    text : str = Field(max_length=300 , min_length=50)
    order : int = Field(default=0 , max_digits=999)

class CreateContractDto (BaseModel) :
    title : str = Field(max_length=30 , min_length=3)
    description : str = Field(max_length=300 , min_length=30) 
    contract_clause : list[CreateContractClause] = Field(max_length=999 , min_length=1)
    party_name : str = Field(max_length=50 , min_length=20)
    party_national_code : str = Field(max_length=11 , min_length=11)
    party_phone : str = Field(max_length=13 , min_length=10)


class CreateSingeContractDto (BaseModel) :
    title : str = Field(max_length=30 , min_length=3)
    description : str = Field(max_length=300 , min_length=30)
    party_name : str = Field(max_length=50 , min_length=20)
    party_national_code : str = Field(max_length=11 , min_length=11)
    party_phone : str = Field(max_length=13 , min_length=10)
    school_name : str = Field(max_length=50 , min_length=20)

class AddContractClauseDto(CreateContractClause) :
    contract_id : str = Field(max_length=36 , min_length=36)

class GetByContractId (BaseModel) :
    contract_id : str = Field(max_length=36 , min_length=36)


class SignContract(GetPhoneDto) :
    contract_id : str = Field(max_length=32 , min_length=32)



class VerifySignDto (GetPhoneDto) :
    code : str = Field(max_length=10 , min_length=4)
    contract_id : str = Field(max_length=32 , min_length=32)
