import socket

target = input("Enter the IP: ")

ports = {
    21: "FTP",
    22: "SSH",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS"
}

open_ports = []

print(f"\nScanning {target}...\n")

for port in ports:
    scanner = socket.socket()
    scanner.settimeout(1)

    try:
        scanner.connect((target, port))
        open_ports.append(port)
        print(f"Port {port} ({ports[port]}) is Open")

    except:
        print(f"Port {port} ({ports[port]}) is Closed")

    scanner.close()

print("\nOpen Ports Found:")

for port in open_ports:
    print(f"{port} - {ports[port]}")

with open("scan_report.txt", "w") as file:
    file.write("Port Scan Report\n")
    file.write("================\n\n")

    file.write(f"Target: {target}\n\n")

    file.write("Open Ports Found:\n\n")

    if open_ports:
        for port in open_ports:
            file.write(f"{port} - {ports[port]}\n")
    else:
        file.write("No open ports found.\n")

print("\nReport saved as scan_report.txt")
