from netmiko import ConnectHandler

router = {
    "device_type": "cisco_ios",   # IOS classique (7200, IOSv)
    "host": "192.168.100.1",      # IP DU ROUTEUR GNS3
    "username": "admin",
    "password": "cisco",
    "secret": "cisco",            # enable password
    "port": 22,
}

connection = ConnectHandler(**router)
connection.enable()

print(connection.send_command("show clock"))

interfaces = connection.send_command("show ip interface brief")
with open("interfaces.txt", "w") as f:
    f.write(interfaces)

connection.send_config_set([
    "interface Loopback1",
    "ip address 10.8.8.8 255.255.255.240",
    "no shutdown"
])

print(connection.send_command("show running-config interface Loopback1"))

connection.disconnect()
