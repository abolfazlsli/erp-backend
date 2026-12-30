from core.packages.services import *
from core.utils.secure import create_access_token
import app.schemas.admin as schema
from app.database.users import (
    Role , 
    Admin , 
    Permission , 
    RolePermission ,
    Contract ,
    ContractClause ,
    Owner , 
    SignVerifycation , 
    Origin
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
            party_phone = data.party_phone ,
            party_school_name = data.school_name
        )
    db.add(contract)
    db.commit()
    return OkRes(
        {
            "result" : "contract created sucsess"
        }
    )


async def addContractCluse(
        db : Session , 
        admin : Admin , 
        data : schema.AddContractClauseDto
) :
    contract = await get_or_404(db , Contract , "no contract find" , public_id = data.contract_id)
    contract.contract_clauses.append(
        ContractClause(
            text = data.text,
            order = data.order
        )
    )
    db.commit()
    return OkRes({
        "result" : "contract clause added"
    })


async def blockedContractService (
        db : Session , 
        admin : Admin ,
        data : schema.GetByContractId
) :
    contract = await get_or_404(db , Contract , "no contract found" , public_id = data.contract_id , statut = StatusEnum.active)
    contract.status = StatusEnum.blocked
    owner = await get_or_404(db , Owner , phone = contract.party_phone , national_code = contract.party_national_code)
    owner.origin.status = StatusEnum.blocked
    for unit in owner.origin.units:
        unit.status = StatusEnum.blocked
    db.commit()
    return OkRes(
        {
            "result" : "contract blocked"
        }
    )


async def createSignService (
        db : Session ,
        data : schema.SignContract
) :
    contract = await get_or_404(db , Contract , "no contract found for phone" , party_phone=data.phone , status = StatusEnum.active , public_id = data.contract_id)
    sign = SignVerifycation(
        phone = contract.party_phone , 
        name = contract.party_name ,
        code = random_code(5) , 
        contract_id = contract.id 
    )
    db.add(sign)
    db.commit()
    return OkRes({
        "result" : "code sent via sms"
    })



async def signVerifycationService (
        db : Session , 
        data : schema.VerifySignDto
) :
    sign = await get_or_404(db , SignVerifycation , "no sign found" , phone=data.phone , code=data.code , status = StatusEnum.active , contract_id = data.contract_id)
    sign.status = StatusEnum.active
    sign.contract.party_sign = True
    sign.is_signed = True
    owner = Owner(
        name = sign.name , 
        phone = sign.phone , 
        national_code = sign.contract.party_national_code
    )
    db.add(owner)
    origin = Origin(
        name = sign.contract.party_school_name , 
        addres = sign.contract.description , 
        owner_id = owner.id ,
    )
    # need to fix things here
    db.add(origin)
    db.commit()
    return OkRes({
        "result" : "contract signed"
    })