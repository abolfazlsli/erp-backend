from core.packages.services import *
import app.schemas.user as schema
import app.enums.users as enums
import core.utils.funcs as utils
from app.database.users import (
    VerifycationCodes,
    User,
    LoginLogs,
)


async def sendOtpService(
    db: Session,
    data: schema.SendPhoneDto
):
    reports = db.query(LoginLogs).filter(
        LoginLogs.phone == data.phone,
        LoginLogs.is_sucsess == enums.LoginStatusEnum.FAIL,
        LoginLogs.created_at > utils.rem_time(minutes=5)
    )

    if reports.count() > 5:
        return ForbiddenRes({
            "result": "this phone banned you tried so motch"
        })

    oldVerifycations = db.query(VerifycationCodes).filter(
        VerifycationCodes.expier_at > utils.now(),
        VerifycationCodes.phone == data.phone
    )

    # Keep only the latest valid verification code
    if oldVerifycations.count() > 0:
        codes = oldVerifycations.order_by(
            VerifycationCodes.created_at.desc()
        ).all()

        for old_code in codes:
            db.delete(old_code)

        db.commit()

    length = 4
    code = utils.random_code(length)

    verifyCode = VerifycationCodes(
        phone=data.phone,
        code=code,
        length=length,
        expier_at=utils.add_time(minutes=2)
    )

    db.add(verifyCode)
    db.commit()

    return OkRes({
        "result": {
            "message": "code generated sucsess",
            "length": length
        }
    })


async def verifyOtp(
    db: Session,
    data: schema.VerifyOtpDto
):
    logs  = db.query(LoginLogs).filter(
        LoginLogs.phone == data.phone ,
        LoginLogs.created_at > utils.rem_time(minutes=5), 
        LoginLogs.is_sucsess == enums.LoginStatusEnum.FAIL
    )
    if logs.count() >= 5 :
        return ForbiddenRes({
            "result" : "the phone you entered was banned please call suport"
        })
    verify_code = db.query(VerifycationCodes).filter(
        VerifycationCodes.phone == data.phone,
        VerifycationCodes.code == data.code,
        VerifycationCodes.expier_at > utils.now()
    ).one_or_none()

    if not verify_code:
        log = LoginLogs(
            phone=data.phone,
            log="verify code not valid",
            is_sucsess=enums.LoginStatusEnum.FAIL
        )

        # Delete expired codes
        oldVerifyCodes = db.query(VerifycationCodes).filter(
            VerifycationCodes.phone == data.phone,
            VerifycationCodes.expier_at < utils.now()
        )

        oldVerifyCodes.delete(synchronize_session=False)

        db.add(log)
        db.commit()

        return ForbiddenRes({
            "result": "verification code is invalid or expired"
        })

    # Delete used verification code
    db.delete(verify_code)
    db.commit()

    return OkRes({
        "result": {
            "message": "verification successful"
        }
    })