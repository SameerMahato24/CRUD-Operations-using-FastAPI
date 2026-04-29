from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name : str = Field(max_length=50)
    age : int
    email : EmailStr
    linkedin_url : AnyUrl
    weight : Annotated[float, Field(gt=0, strict = True)]
    married : bool
    allergies : Optional[List[str]] = None
    contact_details : Dict[str, str]

def insert_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print("Inserted")

def update_patient_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print("Updated")

patient_info = {"name" : "Sameer", "email" : "abc@gmail.com", "age" : 30, "linkedin_url" : "http://linkedin.com/1322", "weight" : 75, "married" : True, "allergies" : ["pollen", "dust"], "contact_details" : {"phone" : "9876543210"}}

patient1 = Patient(**patient_info)
insert_patient_data(patient1)