import random , string , datetime


def random_code (length : int = 4) -> str :
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars , k=length))


def add_time(hours=0, minutes=0, seconds=0):
    return datetime.datetime.now() + datetime.timedelta(
        hours=hours,
        minutes=minutes,
        seconds=seconds
    )


def now () :
    return datetime.datetime.now()


def rem_time(hours=0, minutes=0, seconds=0):
    return datetime.datetime.now() - datetime.timedelta(
        hours=hours,
        minutes=minutes,
        seconds=seconds
    )