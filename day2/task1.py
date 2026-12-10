#create an empty list and display no of items 
#using lenght function use while loop limit is 5 
# read a device name from<stdin>  append/add input devicename to an existing list
#display no of items 5 
#using for lopp display list of devices one by one
#dont allow duplicate device names

devices = []
while len(devices) < 5:
    device_name = input("Enter device name: ")
    if device_name not in devices:
        devices.append(device_name)
    else:
        print("Device already exists. Please enter a different device.")

print("Number of items:", len(devices))

for device in devices:
    print(device)