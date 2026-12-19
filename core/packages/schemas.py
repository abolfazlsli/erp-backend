from pydantic import *


class ResponceModel(BaseModel) :
    model_config = ConfigDict(
        from_attributes=True ,
        populate_by_name=True
    )


class ById(ResponceModel) :
    id : str = Field(validation_alias="public_id")



class QuerySize(BaseModel):
    offset: int = Field(default=0, ge=0, le=30)
    limit: int = Field(default=10, ge=0, le=30)