from netmiko import ConnectHandler
from dotenv import load_dotenv
import os

load_dotenv()

cisco_switch = {
    'device_type': 'cisco_ios',
    'host':   os.getenv('host_ip'),
    'username': os.getenv('uname'),
    'password': os.getenv('pswd'),  
}
net_connect = ConnectHandler(**cisco_switch)

try:
    output = net_connect.send_command('show ip int brief')
    print(output)
    
    with open("switch_output.txt", "a") as f:
        f.write(output + "\n\n")


    output = net_connect.send_command('show version')
    print(output)
    
    with open("switch_output.txt", "a") as f:
        f.write(output + "\n")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    net_connect.disconnect()