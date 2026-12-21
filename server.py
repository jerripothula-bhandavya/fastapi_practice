# from fastapi import FastAPI
# from data import students_data
# from schema import Student_model

# app = FastAPI()

# @app.get('/')
# def x():
#     return{"message":"Hello Everyone"}

# @app.get('/welcome/')
# def welcome():
#     return{"welcome to learn fast api"}

# @app.get('/students/')
# def stu_info():
#     return{"data":students_data}

# @app.get('/students')
# def student_info(stu_id:int=None):
#     if stu_id is None:
#         return students_data
#     for stu in students_data:
#         if stu['id']==stu_id:
#             return{"data":stu}
#     return {"data":"student not found"}    

# @app.post("/add_student/")
# def add_student(stu_data:Student_model):
#     students_data.append(stu_data)
#     return {"new_data":stu_data}


# @app.delete("/delete_student/{id}")
# def delete_stu(id:int):
#     for stu in students_data:
#         if stu["id"]  == id:
#             students_data.pop(students_data.index(stu))
#         return {"message":"student deleted!!"}    


# @app.patch("/update_student/")
# def update_stu(new_data:Student_model):
#     new_data = dict(new_data)
#     for stu in students_data:
#         if stu["id"] == new_data["id"]:
#             stu["name"] = new_data["name"]
#     return {"message":"student updated!!"}        



from fastapi import FastAPI
from db import connection
from schema import Employee_model

app = FastAPI()

@app.get("/")
def default():
    return {"Message":"Welcome To Employee Management app!!"}

@app.get("/all_employees/")
def all_emp():
    cursor=connection.cursor()
    cursor.execute("select * from employees")
    data=cursor.fetchall()
    cursor.close()
    connection.close()
    return{"Employees":data}


@app.post("/add_emp/")
def add_employee(emp:Employee_model):
    emp=dict(emp)
    cursor = connection.cursor()
    cursor.execute("insert into employees values(%s,%s,%s,%s,%s)",[emp["emp_id"],emp["name"],emp["department"],emp["salary"],emp["mob"]])
    connection.commit()
    cursor.close()
    connection.close()
    return{"message":"emp created","data":emp}


@app.patch("/update_emp/")
def update_emp(emp:Employee_model):
    emp=dict(emp)
    cursor=connection.cursor()
    cursor.execute("update employees set name=%s where mob=%s",[emp["name"],emp["mob"]])
    connection.commit()
    cursor.close()
    connection.close()
    return {"message":"Emp updated"}


@app.delete("/delete_emp/{mob}")
def delete_emp(mob:str):
    cursor = connection.cursor()
    cursor.execute("delete from employees where mob=%s",[mob])
    connection.commit()
    cursor.close()
    connection.close()
    return {"Msg":"Emp deleted"}


