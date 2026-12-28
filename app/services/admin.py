from core.packages.services import *
from core.utils.secure import create_access_token
import app.schemas.admin as schema
from app.database.users import (
    Role , 
    Admin , 
    Permission , 
    RolePermission ,
    Contract ,
    ContractClause
)



async def loginAdminService (
        db : Session , 
        data : schema.LoginAdminDto
) :
    admin = await get_or_404(db , Admin , "cant find admin" , username = data.username , password = data.password)
    token = create_access_token({
        "admin_id" : admin.public_id
    }) 
    return OkRes({
        "result" : {
            "token" : token
        }
    })





async def createWholeContractService (
        db : Session , 
        admin : Admin ,
        data : schema.CreateContractDto 
) :
    
    contract = Contract(
        status = StatusEnum.pendding ,
        title = data.title , 
        description = data.description , 
        party_name = data.party_name , 
        party_national_code = data.party_national_code , 
        party_phone = data.party_phone
    )
    for contract_clause in data.contract_clause :
        contract.contract_clauses.append(
            ContractClause(
                text = contract_clause.text , 
                order = contract_clause.order
            )
        )
    db.add(contract)
    db.commit()
    return OkRes(
        {
            "result" : "contract created sucsess"
        }
    )


async def createContractService (
        db : Session , 
        admin : Admin , 
        data : schema.CreateSingeContractDto
) :
    contract = Contract(
            status = StatusEnum.pendding ,
            title = data.title , 
            description = data.description , 
            party_name = data.party_name , 
            party_national_code = data.party_national_code , 
            party_phone = data.party_phone
        )
    db.add(contract)
    db.commit()
    return OkRes(
        {
            "result" : "contract created sucsess"
        }
    )