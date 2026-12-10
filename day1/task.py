#write a program
# read a port number from <stdin>
#test input port number range is 5001-5999
#intialize app name is CRM
#initialize app name is demoAPP
#display app name name and running port number to monitor
port_number = int(input("Enter port number: "))
#test if port number is in the range 5001-5999
if 5001 <= port_number <= 5999:
    print("Port number is CRM")
else:
    print("Port number is Demoapp")

print(f"App name: {app_name}, Demo app name: {demo_app_name}, Running port number: {port_number}")

#test-innpiut login user is root <or> admin
#read port number and intialize app details
#display app details if login user is admin
#display message your not admin if login user is not matched
