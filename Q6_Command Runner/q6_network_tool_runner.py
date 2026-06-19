import os
print("Current folder:", os.getcwd())
import subprocess

commands = ["ping 127.0.0.1 -n 2", "netstat", "nmap", "iperf3"]

report = []

for cmd in commands:
    try:
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
        report.append(f"COMMAND: {cmd}\n{output}\n")

    except Exception as e:
        report.append(f"COMMAND: {cmd}\nSKIPPED or not installed\n")

with open("../network_report.txt", "w") as f:
    f.write("\n".join(report))

print("Report generated: network_report.txt")