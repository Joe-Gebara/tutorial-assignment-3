import sqlite3
db = sqlite3.connect("joe_database.db")
cursor = db.cursor()

cursor.execute("PRAGMA foreign_keys=ON")

cursor.execute("CREATE TABLE IF NOT EXISTS student(studentID int primary key, stdNAME text, stdAGE int)")

cursor.execute("CREATE TABLE IF NOT EXISTS registered_courses(studentID int, courseID int, primary key(studentID,courseID), foreign key(studentID) REFERENCES student(studentID))")
# the primary key(studentID, courseID) prevents from duplicate registers

cursor.execute("CREATE TABLE IF NOT EXISTS grades(studentID int, courseID int, recievedGRADE int, primary key(studentID,courseID), foreign key(studentID) REFERENCES student(studentID))")
# to be able to get the maximum grade and the average garde of a certain student we need to plug in some students in the table and some grades therefore we insert some examples

cursor.execute("INSERT INTO student VALUES (1, 'Joe', 20)")
cursor.execute("INSERT INTO student VALUES (2, 'Maria', 21)")

cursor.execute("INSERT INTO grades VALUES (1, 101, 85)")
cursor.execute("INSERT INTO grades VALUES (1, 102, 92)")
cursor.execute("INSERT INTO grades VALUES (2, 101, 78)")

# we inserted some students and we are ready to compute the maximum grade and the average grade

db.commit()

cursor.execute("SELECT MAX(recievedGRADE) FROM grades WHERE studentID = ?", (1,))
print("Maximum grade:", cursor.fetchone()[0])

cursor.execute("SELECT AVG(recievedGRADE) FROM grades WHERE studentID = ?", (1,))
print("Average grade:", cursor.fetchone()[0])

db.close()
