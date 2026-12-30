from core.packages.controllers import *
from core.packages.controllers import *
from core.docs.admin import *
import app.schemas.admin as schema
import app.services.admin as service

router = APIRouter(
    prefix="/admin" , dependencies=Depends , tags=["admin - actions"]
)




@router.get("/me")
async def get_admin_profile (
    db : Annotated[Session , Depends(get_db)] , 
    admin : Annotated[Admin , Depends(admin_requier)] ,
):
    return {
        "result" : {
            "admin_id" : admin.public_id , 
            "name" : admin.name , 
            "username" : admin.username
        }
    }


@router.post("/login")
async def login_admin (
    db : Annotated[Session , Depends(get_db)] , 
    data : schema.LoginAdminDto 
) :
    return await service.loginAdminService(db , data)

@router.post("/create-whole-contract")
async def create_role(
    db : Annotated[Session , Depends(get_db)] , 
    admin : Annotated[Admin , Depends(admin_requier)] , 
    data : Annotated[schema.CreateContractDto , Body()]
) :
    return await service.createWholeContractService(db , admin , data)


@router.post("/create-contract")
async def create_contract (
    db : Annotated[Session , Depends(get_db)] , 
    admin : Annotated[Admin , Depends(admin_requier)] , 
    data : Annotated[schema.CreateSingeContractDto , Body()]
) :
    return await service.createContractService(db , admin , data)


@router.put("/add-contract-clause")
async def add_contract_clause (
    db : Annotated[Session , Depends(get_db)] , 
    admin : Annotated[Admin , Depends(admin_requier)] , 
    data : Annotated[schema.AddContractClauseDto , Body()]
) :
    return await service.addContractCluse(db , admin , data)


@router.delete("/blocked-contract")
async def pendding_contract(
    db : Annotated[Session , Depends(get_db)] , 
    admin : Annotated[Admin , Depends(admin_requier)] , 
    data : Annotated[schema.GetByContractId , Body()]
) :
    return await service.blockedContractService(db , admin , data)

@router.post("/create-sign-contract")
async def sign_contract (
    db : Annotated[Session , Depends(get_db)] , 
    data : Annotated[schema.SignContract , Body()]
) :
    return await service.createSignService(db , data)