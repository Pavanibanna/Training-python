#keyboard <stdin> ----input() ---python-----print()--->monitor<stdout>
#read/write data from file to python ==> display to monitot(stfout)
#Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
from ast import pattern


emp_csv= "c:\\Users\\Admin\\Downloads\\emp.csv"
#file_object=open(input file,mode)
#file_object.read()=> str or file_object.readlines()=> list of str
#file_object.close()
file_object=open(emp_csv,"r")
data=file_object.read()
lines=file_object.readlines()
print(lines)
print(data[:3])
print(data)
print(data[-3:])

#create a new file and write data to it
#context manager to create a new file and write data to it using for loop

with open(emp_csv,"r") as fobj:
    l=fobj.readlines()
    for var in l:
            print(var.strip())

#find str/grep command demonstration
#open and read input file-line by line
#use membership operator search pattern
#display mmatched pattern lines only-if only style
#pattern = "search_string"
#disturebuted pattern-pyspark
with open(emp_csv,"r") as fobj:
    with open('emp_sales.csv','w') as wobj:
         l=fobj.readlines()
         for var in l:
             if 'sales' in var:
                 print(var.strip())
                 wobj.write(var)