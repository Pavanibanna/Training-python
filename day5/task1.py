# Task
# -------
# Create a new table - emp
#                         |->empID,empName,empDept,empPlace,empCost
# open an existing emp.csv file - read a file content line by line
#  -> split each line into multiple values
#  -> insert splitted output data into DB(Database)
#  -> commit DB
#
# create an interactive user input - read an emp dept from <STDIN>
# search input emp dept details ->fetch the matched records from <DB>
#
# -> Create a new r1.log file - append mode
# -> write empName,empDept,empCost to r1.log file - each field sep by :
# -> close the DB and file.
import sqlite3
conn = sqlite3.connect('empss.db')
sth = conn.cursor()
sth.execute("create table emp(empID INT,empName TEXT,empDept TEXT,empPlace TEXT,empCost INT)")

with open('emp.csv', 'r') as f:
    for line in f:
        empID, empName, empDept, empPlace, empCost = line.strip().split(',')
        sth.execute("insert into emp(empID, empName, empDept, empPlace, empCost) values(?,?,?,?,?)", (empID, empName, empDept, empPlace, empCost))
conn.commit()


emp_dept = input("Enter emp dept: ")
sth.execute("select empName, empDept, empCost from emp where empDept=?", (emp_dept,))
rows = sth.fetchall()
with open('r1.log', 'a') as log_file:
    for row in rows:
        log_file.write(':'.join(map(str, row)) + '\n')

conn.close()

