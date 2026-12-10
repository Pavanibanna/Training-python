records= ('101','raj','sales','pune',1000)
#iterate a given tuple
#display emp name in title case 
#display emp working city in uppercase
#calculate sum of emps cost and displaay total cost at the end


total_cost = 0
for record in [records]:
    emp_id, emp_name, emp_dept, emp_city, emp_cost = record
    print("Employee Name:", emp_name.title())
    print("Employee City:", emp_city.upper())
    total_cost += int(emp_cost)

print("Total Cost:", total_cost)
