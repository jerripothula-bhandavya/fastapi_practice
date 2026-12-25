# import mysql.connector

# connection = mysql.connector.connect(
#     user = "root",
#     host = "localhost", #127.0.0.1
#     password= "Bhandavya@123",
#     port = 3306,
#     database = "api_db"
# )

# cursor = connection.cursor()
# cursor.execute("select * from employees")

# rows = cursor.fetchall()
# print(rows)
# print("Executed")

import os 
from dotenv import load_dotenv

load_dotenv()

import psycopg2 
connection=psycopg2.connect(
    user = "avnadmin",
    host = "postgresql-sample-jerripothulabhandavya-2370.c.aivencloud.com",
    password = os.getenv("AIVEN_PASSWORD"),
    port = 10429,
    database = "defaultdb"
)

# print("Connected to cloud")
# cursor = connection.cursor()
# cursor.execute("""create table if not exists Employees(
# emp_id int not null,
# name varchar(20) not null,
# department varchar(20) not null,
# salary numeric(10,2) not null,
# mob varchar(10) primary key)""")

# connection.commit()
# print("Employee table created Successfully")