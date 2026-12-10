#task
#read a shell name from <stdin>
shell_name = input("Enter shell name: ")
#test input shell name is bash initialize shell profile details intialize config filename /etc/bashrc
#test input shell name is ksh initialize shell profile details intialize config filename /etc/kshrc
#test input shell name is csh initialize shell profile details intialize config filename /etc/cshrc
#default shell name is /bin/login profile file /etc/profile
#display - shell name profile name 
if shell_name == "bash":
    shell_profile_details= "Bash profile details"
    config_filename = "/etc/bashrc"
    print(f"Shell name: {shell_name}, Profile details: {shell_profile_details}, Config filename: {config_filename}")
elif shell_name == "ksh":
    shell_profile_details= "Ksh profile details"
    config_filename = "/etc/kshrc"
    print(f"Shell name: {shell_name}, Profile details: {shell_profile_details}, Config filename: {config_filename}")
elif shell_name == "csh":
    shell_profile_details= "Csh profile details"
    config_filename = "/etc/cshrc"
    print(f"Shell name: {shell_name}, Profile details: {shell_profile_details}, Config filename: {config_filename}")
else:
    shell_profile_details= "Default profile details"
    config_filename = "/etc/profile"
    print(f"Shell name: {shell_name}, Profile details: {shell_profile_details}, Config filename: {config_filename}")
