#import<module>
#config_files=<module>.fx()
config_files=('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
#delete ist index
#append new config c://win32//f1.ccfg
#modify 0th indexx /etc/hosts
config_files = list(config_files)
del config_files[1]
config_files.append('c://win32//f1.ccfg')
config_files[0] = '/etc/hosts'
print("Updated config files:", config_files)
