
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

    users: Mapped[list["User"]] = relationship(
        back_populates="role"
    )

    role_permissions: Mapped[list["RolePermission"]] = relationship(
        back_populates="role",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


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




