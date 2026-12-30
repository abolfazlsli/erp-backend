
from core.packages.database import *
import app.enums.users as enums



class Admin(BasicTable) :
    __tablename__ = "admin"
    name : Mapped[str] = mapped_column()
    username : Mapped[str] = mapped_column(
        nullable=False ,
        unique=True
    )

    password : Mapped[str] = mapped_column(
        nullable=False 
    )

    bio : Mapped[str | None] = mapped_column(
        nullable=True
    )


class ContractClause(BasicTable) :
    __tablename__ = "contract_clause"
    text : Mapped[str] = mapped_column(
        nullable=False
    )
    order : Mapped[int] = mapped_column(
        nullable=False , 
        default=0 ,
        server_default=0
    )
    contracts_id : Mapped[int] = mapped_column(
        ForeignKey("contracts.id") ,
        nullable=False , 
    )

    contract : Mapped["Contract"] = relationship(
        back_populates="contract_clauses"
    )

class Contract (BasicTable) :
    __tablename__ = "contracts" 
    title : Mapped[str] = mapped_column(
        nullable=False
    )
    description : Mapped[str] = mapped_column(
        nullable=False 
    )
    party_name : Mapped[str] = mapped_column(
        nullable=False
    )
    party_national_code : Mapped[str] = mapped_column(
        nullable=False
    )
    party_phone : Mapped[str] = mapped_column(
        nullable=False
    )

    party_sign : Mapped[bool] = mapped_column(
        nullable=False ,
        default=False ,  
    )

    party_school_name : Mapped[str] = mapped_column(
        nullable=False, 
        unique=True ,
    )

    contract_clauses : Mapped[list['ContractClause']] = relationship(back_populates="contract")
    sign : Mapped["SignVerifycation"] = relationship(back_populates="contract" , uselist=False)

class Owner(BasicTable) :
    __tablename__ = "owners"

    name : Mapped[str] = mapped_column(nullable=False)
    phone : Mapped[str] = mapped_column(nullable=False , unique=True)
    national_code : Mapped[str] = mapped_column(nullable=False , unique=True)

    origin : Mapped["Origin | None"] = relationship(back_populates="owner" , uselist=False)

class Origin (BasicTable) :
    __tablename__ = "origins"

    name : Mapped[str] = mapped_column(nullable=False)
    addres : Mapped[str] = mapped_column(nullable=False)
    owner_id : Mapped[int] = mapped_column(
        ForeignKey("owners.id") ,
        nullable=False ,
    )
 
    owner : Mapped["Owner"] = relationship(back_populates="origin")
    units : Mapped[list['Units']] = relationship(back_populates="origin")



class Units (BasicTable) :
    __tablename__ = "units"

    name : Mapped[str] = mapped_column(nullable=False)
    caption : Mapped[str] = mapped_column(nullable=False)
    origin_id : Mapped[int] = mapped_column(nullable=False)

    origin : Mapped["Origin"] = relationship(back_populates="units")

class Permission(BasicTable):
    __tablename__ = "permissions"

    label: Mapped[str] = mapped_column(
        nullable=False
    )

    code: Mapped[str] = mapped_column(
        nullable=False,
        unique=True,
        index=True
    )

    role_permissions: Mapped[list["RolePermission"]] = relationship(
        back_populates="permission",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


class RolePermission(BasicTable):
    __tablename__ = "role_permissions"

    __table_args__ = (
        UniqueConstraint("role_id", "permission_id"),
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey(
            "roles.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    permission_id: Mapped[int] = mapped_column(
        ForeignKey(
            "permissions.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )

    role: Mapped["Role"] = relationship(
        back_populates="role_permissions"
    )

    permission: Mapped["Permission"] = relationship(
        back_populates="role_permissions"
    )


class Role(BasicTable):
    __tablename__ = "roles"

    label: Mapped[str] = mapped_column(
        nullable=False,
        unique=True
    )

    caption: Mapped[str | None] = mapped_column(
        nullable=True
    )

    unit_id : Mapped[int] = mapped_column(
        ForeignKey("units.id" ) ,
        nullable=False , 
    )

    users: Mapped[list["User"]] = relationship(
        back_populates="role"
    )

    role_permissions: Mapped[list["RolePermission"]] = relationship(
        back_populates="role",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    role_filds : Mapped[list["RoleFilds"]] = relationship(
        back_populates="role" , 
        cascade="all, delete-orphan" ,
        passive_deletes=True
    )


class RoleFilds (BasicTable) : 
    __tablename__ = "role_filds"
    label : Mapped[str] = mapped_column(String(50) ,nullable=False)

    name : Mapped[str] = mapped_column(
        String(50) ,
        nullable=False ,
    )

    key : Mapped[str] = mapped_column(
        String(50) , 
        nullable=False , 
        unique=True , 
        default=lambda: str(uuid4())
    )
    type_of : Mapped[enums.TypeOfEnum] = mapped_column(
        enums.Enum(enums.TypeOfEnum) , 
        nullable=False,
        default=enums.TypeOfEnum.STRING ,
        server_default=enums.TypeOfEnum.STRING
    )

    form_step_id : Mapped[int] = mapped_column(
        ForeignKey("form_steps.id") ,
        nullable=False)
    role_id : Mapped[int] = mapped_column(ForeignKey("roles.id" , ondelete="CASCADE") , nullable=False)

    role : Mapped["Role"] = relationship(back_populates="role_filds")
    form_step : Mapped["FormSteps"] = relationship(back_populates="filds")



class FormSteps (BasicTable) :
    __tablename__ = "form_steps"
    name : Mapped[str] = mapped_column(nullable=False)
    caption : Mapped[str | None] = mapped_column(nullable=True)
    order : Mapped[int] = mapped_column(nullable=False , default=0 , server_default=0)

    icon_url : Mapped[str] = mapped_column(nullable=True)
    filds : Mapped[list["RoleFilds"]] = relationship(back_populates="form_step")


class User(BasicTable):
    __tablename__ = "users"

    phone: Mapped[str] = mapped_column(
        nullable=False,
        unique=True
    )

    username: Mapped[str] = mapped_column(
        nullable=False,
        unique=True
    )

    national_code: Mapped[str] = mapped_column(
        nullable=False,
        unique=True,
        index=True
    )

    role_id: Mapped[int | None] = mapped_column(
        ForeignKey(
            "roles.id",
            ondelete="SET NULL"
        ),
        nullable=True
    )

    role: Mapped["Role | None"] = relationship(
        back_populates="users"
    )


class VerifycationCodes (BasicTable) :
    __tablename__ = "verifycation_codes"
    __table_args__ = (
        Index("ix_verification_phone_expiry", "phone", "expier_at"),
        UniqueConstraint("code" , "phone") ,
    )

    code : Mapped[str] = mapped_column(
        nullable=False ,
        unique=False
    )

    length : Mapped[int] = mapped_column(
        nullable=False , 
        default=4 , 
        server_default=4
    )

    phone : Mapped[str] = mapped_column(
        nullable=False ,
        unique=False
    )

    expier_at : Mapped[datetime] = mapped_column(
        nullable=False , 
    )

    


class LoginLogs (BasicTable) :
    __tablename__ = "login_logs"
    __table_args__ = (
            Index("ix_login_logs_phone_created", "phone", "created_at"),
        )

    phone : Mapped[str] = mapped_column(
        nullable=False ,
    )

    is_sucsess : Mapped[enums.LoginStatusEnum] = mapped_column(
        enums.Enum(enums.LoginStatusEnum) , 
        nullable=False ,
        default=enums.LoginStatusEnum.SUCSESS
    )

    log : Mapped[str] = mapped_column(
        nullable=False ,
    )







class SignVerifycation (BasicTable) :
    __tablename__ = "sign_verifycation"

    phone : Mapped[str] = mapped_column(
        nullable=False , 
        unique=True
    )
    name : Mapped[str] = mapped_column(
        nullable=False
    )
    contract_id : Mapped[int] = mapped_column(
        ForeignKey("contracts.id") , 
        nullable=False
    )
    code : Mapped[str] = mapped_column(
        nullable=False , 
    )
    is_signed : Mapped[bool] = mapped_column(
        nullable=False , 
        default=False , 
        server_default=False
    ) 


    contract : Mapped["Contract"] = relationship(
        back_populates="sign"
    )