import mysql.connector
import random
import datetime
import matplotlib.pyplot as plt
from exit import Exit

mydb = mysql.connector.connect(host='localhost', user='root', passwd='raj28', database='quiz_project')
mycursor = mydb.cursor()

def StudentPortal():
    while True:
        print("-"*30)
        print("🧠✨ Welcome to Brain-Buddy Student Portal")
        print("***********************")
        print("1. START QUIZ 🚀✨")
        print("2. LEADERBORDS 🏆📊")
        print("3. LOG-OUT 🔓👋")
        print("-"*10)
        
        opt = int(input("Enter Your Choice : "))
        if opt == 1:
            Quiz()
        elif opt == 2:
            leaderboards()
        elif opt == 3:
            logout()
            Exit()
            return
        else:
            print("⚠️ Please Enter Valid Choice.....")                

def Quiz():
    print("🚀🧠 Ready to Start a Brain-Buddy Quiz 🚀🧠")
    print("🎯⚡ Let's Begin Now")
    print("-"*50)
    
    mycursor.execute("Select * from question")
    data = mycursor.fetchall()
    
    email_id = input("📧 Enter Email Id : ")
    name = input("👤 Enter your Name : ")
    date = datetime.date.today()
    
    total_question = mycursor.rowcount
    to_attempt = int(input(f"Enter the number of Questions to attempt (max {total_question}): "))
    
    question_ids = [i for i in range(1, total_question + 1)]
    question_ids = random.sample(question_ids, to_attempt)
    
    print("🚀⚡ Quiz has Started......")
    c = 1
    score = 0
    for i in range(0,len(question_ids)):
        mycursor.execute("Select * from question where question_id=%s",
                         (question_ids[i],))
        ques = mycursor.fetchone()
        print("--------------------------------------------------------------------------------------------")
        print("Q",c," : ",ques[1],"\nA. ",ques[2],"\t\tB. ",ques[3],"\nC. ",ques[4],"\t\tD. ",ques[5])
        print("--------------------------------------------------------------------------------------------")
        c = c + 1
        ans = None
        while ans == None:
            choice = input("Answer (A, B, C, D) : ")
            if choice == 'A' or choice == 'a':
                ans = ques[2]
            elif choice == 'B' or choice == 'b':
                ans = ques[3]
            elif choice == 'C' or choice == 'c':
                ans = ques[4]
            elif choice == 'D' or choice == 'd':
                ans = ques[5]
            else:
                print("⚠️ Kindly Select A,B,C,D as Option Only....")
        
        if ans == ques[6]:
            print("✔️💯 Correct")
            score = score + 1
        else:
            print("😕❌ Incorrect.. Correct answer is : ",ques[6])
            
    print("🎉👏 Quiz has Ended !! Your Final Score is : ",score)
    mycursor.execute("Select * from scores")
    data = mycursor.fetchall()
    mycursor.execute("insert into scores values(%s,%s,%s,%s)",
                        (email_id,name,score,date))
    mydb.commit()
    input("🔥 Press any Key to Continue : ")


def leaderboards():
    while True:
        print("🧠✨ Welcome to Brain-Buddy Board Portal")
        print("***********************")
        print("1. Score Insights 🚀📊")
        print("2. Brain-Buddy Score Analysis 🧠📊")
        print("3. LOG-OUT 🔓👋")
        print("-"*10)
        
        opt = int(input("Enter Your Choice : "))
        if opt == 1:
            ScoreTable()
        elif opt == 2:
            BarGraph()
        elif opt == 3:
            exitt()
            return
        else:
            print("⚠️ Please Enter Valid Choice.....") 
            
def ScoreTable():
    print("🧠✨ Welcome to Brain-Buddy Quiz")
    print("***********************")
    print("Brain-Buddy Score Insights Board 🧠🏆")
    mycursor.execute("Select email_id, username, score, DENSE_RANK() OVER (ORDER BY score DESC) AS rank_position from scores")
    data = mycursor.fetchall()
    
    print("--------------------------------------------------------------------------------------------")
    print(f"{'Email Id':<25}{'Name':<20}{'Score':<10}{'Rank':<5}")
    print("--------------------------------------------------------------------------------------------")
    
    for i in data:
        print(f"{i[0]:<25}{i[1]:<20}{i[2]:<10}{i[3]:<5}")
    print("*"*50)
        
def BarGraph():
    print("🧠✨ Welcome to Brain-Buddy Quiz")
    print("***********************")
    print("Brain-Buddy Score Analytics 🧠📊")
    mycursor.execute("Select username, score from scores")
    result = mycursor.fetchall()
    username = []
    points = []
    for i in result:
        username.append(i[0])
        points.append(i[1])
    
    plt.figure()
    plt.bar(username, points)
    
    plt.xlabel("Player Name")
    plt.ylabel("Points")
    
    plt.title("Brain-Buddy Score Analysis 🧠📊")
    plt.xticks(rotation = 30)
    plt.tight_layout()
    
    plt.show()

def exitt():
    print("\n🔒👋 Logging out...")
    print("You have been logged out successfully from Board Portal... 🥳👍✅\n")
    
    
def logout():
    print("\n🔒👋 Logging out...")
    print("You have been logged out successfully 🥳👍✅\n")