import mysql.connector
from mysql.connector import Error

import warnings
warnings.filterwarnings("ignore")

def create_server_connection(host_name, user_name, user_password):
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            password = user_password
        )
        print("Your server is running.......")
    except Error as err:
        print(f"Error: '{err}' ")
    return connection

passwd = 'raj28'
db = 'quiz_project'

# Make connection
connection = create_server_connection("localhost", "root", passwd)

# Database creation
def create_database(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        print("Database Created Successfully....")
    except Error as err:
        print(f"Error: '{err}'")
        
create_database_query = "Create database quiz_project"
#create_database(connection, create_database_query)

# database connection
def create_db_connection(host_name, user_name, user_password, db_name):
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            password = user_password,
            database = db_name
        )
        print("MySQL DataBase Connection Successful...")
    except Error as err:
        print(f"Error: '{err}'")
    return connection

# Execute sql queries
def execute_query(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        print("Query Executed Successful.......")
    except Error as err:
        print(f"Error:'{err}'")
        
# Create table Question

create_quiz_table = '''
create table question(
    question_id int primary key,
    question varchar(1000) not null,
    option_1 varchar(100) not null,
    option_2 varchar(100) not null,
    option_3 varchar(100) not null,
    option_4 varchar(100) not null,
    answer varchar(100) not null
)
'''

# connection = create_db_connection("localhost", "root", passwd, db)
# execute_query(connection, create_quiz_table)

# Create Admin Table

create_user_table = '''
create table users(
    email_id varchar(50) primary key,
    username varchar(50) not null,
    dob date not null,
    gender varchar(7) not null,
    mobile_no varchar(15) unique,
    role varchar(15) not null,
    password varchar(20) not null
)
'''

# connection = create_db_connection("localhost", "root", passwd, db)
# execute_query(connection, create_user_table)

# Create Score table
create_score_table = '''
create table scores(
    email_id varchar(50),
    username varchar(50) not null,
    score int not null,
    test_date date not null
)
'''

# connection = create_db_connection("localhost", "root", passwd, db)
# execute_query(connection, create_score_table)