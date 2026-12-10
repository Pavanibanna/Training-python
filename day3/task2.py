import pprint

networks = {} # empty dict
networks_cfg = "C:\\Users\\Admin\\Documents\\training\\network.cfg"
new_network_cfg = "C:\\Users\\Admin\\Documents\\training\\new_networks.cfg"
with open(new_network_cfg,'r') as fobj: # open a network.cfg file
  for var in fobj.readlines(): # read line by line
    var = var.strip() # remove \n
    K,V = var.split('=') # split each line into multiple values
    networks[K] = V # add splitted data to dict

pprint.pprint(networks) # display network

# update
networks['onboot'] = 'true'
networks['bootproto'] = 'static'
# add
networks['IPADDR'] = '10.20.30.40'
networks['PREFIX'] = 24
networks['DOMAIN'] = 'example.com'
networks['DNS1'] = '122.344.55.55'
networks['DNS2'] = '333.444.23.44'

# updated dict
print('') # empty line
pprint.pprint(networks) # display network params

# Create new network config file and write dict data to configFile
with open(new_network_cfg ,'w') as wobj:
  for var in networks:
    wobj.write(f'{var}={networks[var]}\n') # writing updated dict to configFile