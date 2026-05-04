# 🧠 Quiz Management System

A role-based Quiz Management System built using **Python and MySQL**, designed to simulate a real-world backend application with authentication, admin controls, and performance analytics.

---

## 🚀 Features

- 🔐 Role-based login system (**Admin & Student**)
- 📝 Admin panel to **add, update, and manage quiz questions**
- 👨‍🎓 Student portal to **attempt quizzes and track scores**
- 🏆 **Leaderboard system** to rank students based on performance
- 📊 **Bar chart analytics** for visualizing student performance
- 🔄 Full **CRUD operations** using MySQL
- 🔑 User authentication, registration, password management, and logout

---

## 🛠 Tech Stack

- **Language:** Python  
- **Database:** MySQL  
- **Libraries:**  
  - mysql-connector-python  
  - matplotlib (for bar chart analysis)

---

## 🗂 Project Structure
quiz-project/
│
├── login.py
├── register.py
├── admin.py
├── student.py
├── quiz.py
├── database.sql
└── README.md

---

## ⚙️ Database Design

### Users Table
- user_id  
- username  
- password  
- role (admin/student)  
- dob  
- email_id  
- mobile_no  

### Questions Table
- question_id  
- question  
- option1, option2, option3, option4  
- correct_answer  

### Scores Table
- score_id  
- user_id  
- score  
- date  

---

## 📊 Analytics

- Generated **bar charts** to analyze student performance
- Visualized quiz scores for better insights and comparison

---

## 📌 Author

**Shikhar Srivastava**  
Aspiring **Data Analyst | Python Developer | Full Stack Learner**
