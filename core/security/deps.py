from app.database.users import User , Admin , Permission , Role
from core.packages.database import Session , get_db , StatusEnum
from fastapi import Request , HTTPException , status , Depends
from fastapi.security import HTTPAuthorizationCredentials
from core.utils.secure import security_scheme , decode_access_token


credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED , 
    detail="no valid user" , 
    headers={"WWW-Authenticate": "Bearer"},
)



def admin_requier (
        credential : HTTPAuthorizationCredentials = Depends(security_scheme) , 
        db : Session = Depends(get_db)
) -> Admin:
    payload = decode_access_token(credential.credentials)
    if not payload : 
        raise credentials_exception
    admin_id = payload.get("admin_id")
    if not admin_id :
        raise credentials_exception
    admin = db.query(Admin).filter(
        Admin.public_id == admin_id ,
    ).one_or_none()
    if not admin.status == StatusEnum.active :
        raise HTTPException(
            status_code=401 , 
            detail="your acount not active or banned call suport"
        )
    
    return admin


def get_curent_user (
        credential : HTTPAuthorizationCredentials = Depends(security_scheme) ,
        db : Session = Depends(get_db)
) -> User :
    payload = decode_access_token(credential.credentials)
    if not payload : 
        raise credentials_exception
    user_id = payload.get("user_id")
    if not user_id :
        raise credentials_exception
    user = db.query(User).filter(
        User.public_id == user_id , 
    ).one_or_none()
    if not user :
        raise credentials_exception
    if not user.status == StatusEnum.active :
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED , 
            detail="you user blocked"
        )
    return user


def get_user_peremissions (
        user : User
) :
    if not user.role :
        return set()
    return {perm.permission.code for perm in user.role.role_permissions}

def peremission_requier (
        *persmissions : str
) :
    def dependecy (
        user : User = Depends(get_curent_user) , 
    ) :
        user_peremissions = get_user_peremissions(user)
        if not any(code in user_peremissions for code in persmissions):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED , 
                detail="peremission deniane"
            )
        return user
    return dependecy