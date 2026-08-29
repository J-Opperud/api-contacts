from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.schemas.contacts import ContactCreate, ContactResponse, ContactUpdate, ContactCategory


router = APIRouter(
    prefix="/contacts",
    tags=["Contacts"],
    )
#-------------------------------------in memory storage------
contacts: list[ContactResponse] = []
next_id = 1
#------------------------------------------------------------

@router.post("/", response_model=ContactResponse)
def create_contact(contact: ContactCreate):
    global next_id #  counter id 
#-----------------------------------user input------
    new_contact = ContactResponse(
        id=next_id,
        first_name=contact.first_name,
        last_name=contact.last_name,
        email=contact.email,
        phone=contact.phone,
        category=contact.category,
#------------------------------------app input--------
        created_at=datetime.now().isoformat(),
        )
    #----------using now() for time stamp with the iso format for 20XX-XX-XXT00:00:00
#----------------------------------adding to dict--------------------
    contacts.append(new_contact)
    next_id += 1

    return new_contact




@router.get("", response_model=list[ContactResponse])
def get_contact(category: ContactCategory |None = None):
    if category is None:
        return contacts

    return [
        contact
        for contact in contacts
        if contact.category == category
        ]

@router.get("/{id}", response_model=ContactResponse)
def get_contact(id: int):
    for contact in contacts:
        if contact.id == id:
            return contact

    raise HTTPException(
        status_code=404,
        detail="contact not found"
        )

@router.patch("/{id}", response_model=ContactResponse)
def update_contact(id: int, update: ContactUpdate):
    for index, contact in enumerate(contacts):
        if contact.id == id:

            update_data =update.model_dump(exclude_unset=True)

            update_contact = contact.model_copy(update=update_data)

            contacts[index] = update_contact
            return update_contact

    raise HTTPException(
        status_code=404,
        detail="contact not found",
        )


        