import socket
import time

hosts = input("Enter hosts separated by space: ").split()

report = []

for host in hosts:
    start = time.time()

    try:
        ip = socket.gethostbyname(host)
        end = time.time()

        report.append(f"{host} ({ip}) -> Reachable in {round(end-start,4)}s")

    except socket.gaierror:
        report.append(f"{host} -> Unreachable")

with open("../reachability_report.txt", "w") as f:
    f.write("\n".join(report))

print("Report saved.")