from login import Login
import mysql.connector

mydb = mysql.connector.connect(host='localhost',user='root',passwd='raj28',database='quiz_project')
mycursor = mydb.cursor()

def register_Yourself():
    print("***********************")
    print("🧠✨ Welcome to Brain-Buddy Registration Portal 📝✨")
    print("-"*20)
    print("🚨 All Information Prompted are Mandatory to be Filled 🚨")
    
    email_id = input("📧 Enter Your Email-id : ")
    username = input("👤 Enter Your Full Name : ")
    dob = input("🎂 Enter Your Date Of Birth(yyyy-mm-dd) : ")
    gender = input("⚧️  Enter Your Gender (Male/Female) : ")
    mobile_no = input("📱 Enter Your Contact Number : ")
    # Validation
    if len(mobile_no) != 10:
        print("❌ Invalid Mobile Number")
        return
    mobile_no = "+91" + mobile_no
    
    role = input("🎓 Enter Your Role (Admin/Student) : ")
    password = input("🔐 Enter Your Password : ")
    
    mycursor.execute("Select * from users where email_id = %s AND password = %s",(email_id,password))
    data = mycursor.fetchall()
    
    if data:
        print("❌⚠️ User Already Exists... Please Login")
        Login()
    else:
        mycursor.execute("Insert into users values (%s,%s,%s,%s,%s,%s,%s)",
                     (email_id, username, dob, gender, mobile_no, role, password))
        mydb.commit()
        print("✅🎉 Registration Done Successfully.You can Login Now.. 🥳👍")
        Login()