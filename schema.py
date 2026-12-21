from pydantic import BaseModel

class Student_model(BaseModel):
    id:int
    name:str
    marks:int

class Employee_model(BaseModel):
    emp_id:int
    name:str
    department:str
    salary:int
    mob:str    


