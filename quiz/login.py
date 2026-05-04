from admin_portal import AdminPortal
from student import StudentPortal
import mysql.connector
mydb = mysql.connector.connect(host='localhost',user='root',passwd='raj28',database='quiz_project')
mycursor = mydb.cursor()

def Login():
    print("-"*20)
    print("🧠✨ Welcome to Brain-Buddy Login Portal 🔐")
    print("***********************")
    print("🚨 All Information Prompted are Mandatory to be Filled 🚨")
    user = input("📧 Enter Your Email Id :")
    name = input("👤 Enter your Name : ")
    passwd = input("🔑 Enter your Password : ")
    
    query = "Select username, role From users where email_id = %s AND username = %s AND password = %s"
    mycursor.execute(query,(user, name, passwd))
    data = mycursor.fetchone()
    if data:
        username, role = data
        print(f"👤✅ {role.capitalize()} Login Successfully... Welcome {username}")
        if role == "Admin":
            AdminPortal()
        else:
            StudentPortal()
    else:
        print("❌ Invalid Email id or Password")
        incorrectPassword()
        mydb.commit()
        
def incorrectPassword():
    print("👉 Choice any one option:")
    print("1. 🔐 Login Again")
    print("2. 🔁 Change Password")
    print("3. 🚪 Exit")
    opt = 0
    opt = int(input("🎯 Enter your Choice : "))
    while opt != 3:
        if opt == 1:
            Login()
        elif opt == 2:
            change_Password()
        elif opt == 3:
            print("🚪❌ Exiting from change password portal 🔑⚙️")
        else:
            print("⚠️ Enter Vaild Choice")
            
        
def change_Password():
    print("-"*20)
    print("🧠✨ Welcome to Brain-Buddy Change Password Portal")
    print("***********************")
    user = input("📧 Enter Email Id : ")
    old_passwd = input("🔒🔁 Enter Old Password : ")
    new_passwd = input("🔑✨ Enter New Password : ")
    mycursor.execute("Select * From users where email_id = %s AND password = %s",(user, old_passwd))
    data = mycursor.fetchone()
    
    if data:
        mycursor.execute("UPDATE users SET password=%s Where email_id=%s",
                     (new_passwd, user))
        mydb.commit()
        print("🎉✅ Password Changed Successfully")
        print("🔐👉 Now Login Again...")
        Login()
    else:
        print("❌ Invalid Email Id or Password")
    