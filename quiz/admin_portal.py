import mysql.connector

mydb = mysql.connector.connect(host='localhost', user='root', passwd='raj28', database='quiz_project')
mycursor = mydb.cursor()

def AdminPortal():
    while True:
        print("-"*30)
        
        print("🧠✨ Welcome to Brain-Buddy Admin Portal")
        print("***********************")
        print("1. ENTER QUESTIONS 📝➕")
        print("2. STUDENT RECORD 📊👨‍🎓")
        print("3. LOG-OUT 🔓👋")
        print("-"*10)
        
        opt = int(input("⌨️ Enter your Choice : "))
        if opt == 1:
            Question()
        elif opt == 2:
            show_Student()
        elif opt == 3:
            logout()
            return
        else:
            print("⚠️ Please Enter Valid Choice.....")
            
def Question():
    key = 'Y'
    while key=='Y' or key=='y':
        print("Welcome to Question Portal")
        print("***********************")
        question=input("Enter the Question : ")
        option_1=input("Enter the Option 1 : ")
        option_2=input("Enter the Option 2 : ")
        option_3=input("Enter the Option 3 : ")
        option_4=input("Enter the Option 4 : ")
        answer = 0
        
        while answer == 0:
            option = int(input("Which option is correct answer(1,2,3,4): "))
            if option==1:
                answer=option_1
            elif option==2:
                answer=option_2
            elif option==3:
                answer=option_3
            elif option==4:
                answer=option_4
            else:
                print("Please choose the correct option as answer..")
                
        mycursor.execute("Select * from question")
        data = mycursor.fetchall()
        question_id=(mycursor.rowcount)+1
        mycursor.execute("insert into question values(%s,%s,%s,%s,%s,%s,%s)",
                         (question_id,question,option_1,option_2,option_3,option_4,answer))
        mydb.commit()
        key=input("Question added Successfully... Do you want to add more Question (Y/N) : ")
        
                
def show_Student():
    print("-"*30)
    print("🧠✨ Welcome to Brain-Buddy Admin Portal")
    print("***********************")
    mycursor.execute("Select users.email_id, users.username, users.dob, users.gender, users.password, scores.score, scores.test_date FROM users JOIN scores ON users.email_id = scores.email_id WHERE users.role ='student'")
    data = mycursor.fetchall()
    print("--------------------------------------------------------------------------------------------------------------------------")
    print(f"{'Email_Id':<25}{'Name':<15}{'Date Of Birth':<10}{'Gender':<10}{'Password':<15}{'Score':<10}{'Test Date':<10}")
    print("---------------------------------------------------------------------------------------------------------------------------")
    
    for i in data:
        print(f"{i[0]:<25}{i[1]:<15}{i[2]:<10}{i[3]:<10}{i[4]:<15}{i[5]:<10}{i[6]:<10}")
        
    print("*"*50)

def logout():
    print("\n🔒👋 Logging out...")
    print("You have been logged out successfully 🥳👍✅\n")
    
    
    