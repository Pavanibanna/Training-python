#create an empty file
#read a netwoks.cfg file- read line by line
#split each line into multiple values based on initialize splitted values to dict(key:value)
#update: onboot=root
#botoproto=static
#add: IPADDR=10.20.30.40 Prefix=24 domain=example.com 
#dns1=122.344.55.55
#dns2=333.444.23.23
#display update dict
#create a new network config file(ex:new_network.cfg)
#write update dict data-> new_networks.cfg file ()
#                                (INI format) onboot=true
#c:\Users\Admin\Downloads\networks.cfg
network_cfg = "c:\\Users\\Admin\\Downloads\\networks.cfg"
new_network_cfg = "new_networks.cfg"

network_dict = {}

with open(network_cfg, "r") as fobj:
    for line in fobj:
        if "=" in line:
            key, value = line.strip().split("=", 1)
            network_dict[key] = value

#update values
network_dict["onboot"] = "root"
network_dict["bootproto"] = "static"

#add new values
network_dict["IPADDR"] = "10.20.30.40"
network_dict["Prefix"] = "24"
network_dict["domain"] = "example.com"
network_dict["dns1"] = "122.344.55.55"
network_dict["dns2"] = "333.444.23.23"

#display updated dict
print(network_dict,"\n")

#write updated dict to new network config file
with open(new_network_cfg, "w") as fobj:
    for key, value in network_dict.items():
        fobj.write(f"{key}={value}\n")
    print(f"Updated network config written to {new_network_cfg}")