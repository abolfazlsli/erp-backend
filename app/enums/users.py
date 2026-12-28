from core.packages.enums import *

class LoginStatusEnum (str , enum.Enum) :
    SUCSESS = "sucsess"
    FAIL = "fail"


class TypeOfEnum (str , enum.Enum) :
    STRING = "string"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    SELECT = "select"
    MULTISELECT = "multiselect"
    FILE = "file"
