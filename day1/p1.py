#variables
#ghost prompting
p="pavani"
eid="12pav"
pcost=16230
pstatus=True
print(p)
print('emp name is :', p)
print('emp id is :', eid)
print('emp cost is :', pcost)
print('emp status is :', pstatus)
print('emp name is :%s' %p)
print('emp id is :%s' %eid)
print('emp cost is :%d' %pcost)
print('emp status is :%s' %pstatus)
#intialization===================================
print(f'emp name is :{p},')
print(f'{p} eid is :{eid}')
#multiline string=========
print(f'''emp name is :{p}
--------------------
p{p} ID is:{eid}''')

# example 
name="cisco"
Id="123cisco"
room="kuruba1"
roomid=123
print(f''' name is :{name}
ID is :{Id}
Room is :{room}
Room ID is :{roomid}''')
print(f'{p} Id is :{eid} room is :{room} room ID is :{roomid}')

# type casting=============
g=45
print(g)
print(float(g))
print(str(g))

#boolean======
print(type(True))
print(bool(-1))

#Keyboard(<stidin>)-<--input()--python--print()->monitor 
name=input("Enter your name: ")
print(f'Hello, {name}')
print(name,type(name))

# write a python program read a productname, productid,cost,dispatch status from<stdin>
#use print()-display product detils to monitor
#Not: keep interactive input
productname=input("Enter product name: ")
productid=input("Enter product ID: ")
cost=float(input("Enter product cost: "))
dispatch_status=input("Enter dispatch status: ")

print(f'Product name is :{productname}')
print(f'Product ID is :{productid}')
print(f'Product cost is :{cost}')
print(f'Dispatch status is :{dispatch_status}')