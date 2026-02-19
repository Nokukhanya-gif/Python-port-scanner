import socket

target = input("Enter target IP or website:")

start_port = 1
end_port = 1024

print(f"Scanning{target}...\n")


for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    results = s.connect_ex((target)) 

    if results == 0:
        print(f"Port{port} is open")

    s.close()

    print("/nScan complete.") 