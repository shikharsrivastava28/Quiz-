import sys
import mysql.connector
mydb = mysql.connector.connect(host='localhost',user='root',passwd='raj28',database='quiz_project')
mycursor = mydb.cursor()


def Exit():
    print("😊🌟 Thank you so much for participating in Brain-Buddy Quiz 🎉")
    print("👋 You have been logged out successfully........")
    print("-"*20)
    mycursor.close()
    mydb.close()
    sys.exit()
    

    