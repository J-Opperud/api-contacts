from pydantic import BaseModel, Field, field_validator
from enum import Enum
#--------------------------------data Validation------------------------
class ContactCategory(str, Enum):
    PERSONAL = "personal"
    WORK = "work"
    FAMILY = "family"
#-------------------------------------------------------------------------



#------------------------------------create-------------------------------
class ContactCreate(BaseModel):
    first_name: str = Field(
        min_length=1, max_length=50
        )

    last_name: str = Field(
        min_length=1, max_length=50
        )

    email: str

    phone: str | None = Field(
        default=None,min_length=10, max_length=15
        )

    category: ContactCategory


    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("Email must contain @")
        return value
#-------------------------------------------------------------------------

#-------------------------------------Update------------------------------
class ContactUpdate(BaseModel): 
    first_name: str | None = Field(
        default=None, min_length=1, max_length=50
        )   

    last_name: str | None = Field(
        default=None, min_length=1, max_length=50
        )

    email: str | None = None

    phone: str | None = Field(
        default=None, min_length=10, max_length=15
        )

    category: ContactCategory | None = None

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) ->str:
        if value is not None and "@" not in value:
            raise ValueError("Email must contain @")
        return value
    # everything is optional for update intentional design.
#-------------------------------------------------------------------------

#-----------------------------------API Response--------------------------
class ContactResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    phone: str | None
    category: ContactCategory
    created_at: str
#-------------------------------------------------------------------------

    
    