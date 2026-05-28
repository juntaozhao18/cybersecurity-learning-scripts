import re

def parse_nmap_file(filename):
    open_ports = []

    with open(filename, "r") as file:
        for line in file:
            match = re.search(r"(\d+/tcp)\s+open\s+(\S+)", line)
            if match:
                port = match.group(1)
                service = match.group(2)
                open_ports.append((port, service))

    return open_ports


filename = "sample_nmap.txt"
results = parse_nmap_file(filename)

print("Nmap Open Port Summary")
print("----------------------")

if results:
    for port, service in results:
        print(f"Port: {port} | Service: {service}")
else:
    print("No open ports found.")
