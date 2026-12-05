import sqlite3

conn = sqlite3.connect("maktab.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE if NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    score INTEGER,
    course TEXT
)
""")

talabalar = [("Ali Valiyev", 20, 85, "Python Backend"),
    ("Jasur Toshmatov", 22, 74, "Python Backend"),
    ("Madina Rustamova", 21, 91, "Python Backend"),
    ("Dostonbek Qodirov", 19, 66, "Python Backend"),
    ("Malika Karimova", 19, 92, "Frontend"),
    ("Sardor Rahimov", 20, 68, "Frontend"),
    ("Zarina Olimova", 21, 95, "Data Science"),
    ("Timurbek Alimov", 23, 88, "Data Science")]

# cur.executemany(
#     "INSERT INTO students (name, age, score, course) VALUES (?, ?, ?, ?)",talabalar
# )

cur.execute(
    "SELECT course, COUNT (*) AS Soni FROM students GROUP BY course"
)

data = cur.fetchall()
print(data)

cur.execute(
    "SELECT course, AVG(score) AS Ortacha_qiymati FROM students GROUP BY course"
)
for row in cur.fetchall():
    print(row)

cur.execute(
    "SELECT MAX (score) FROM students "
)
for i in cur.fetchall():
    print("Eng yuqori ball:",i)


cur.execute(
    "SELECT MIN (score) FROM students "
)

for i in cur.fetchall():
    print("Eng past ball:",i)


cur.execute(
    "SELECT SUM (score) FROM students "
)

for i in cur.fetchall():
    print("Barcha baholar yig'indisi:",i)


conn.commit()
conn.close()