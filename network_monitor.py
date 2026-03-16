import subprocess
import csv
import time
from datetime import datetime

# Read servers from file
with open("servers.txt") as f:
    servers = f.read().splitlines()

def ping(server):
    command = ["ping", "-c", "1", server]
    result = subprocess.run(command, capture_output=True)
    if result.returncode == 0:
        return "UP"
    else:
        return "DOWN"

while True:
    for server in servers:
        status = ping(server)
        current_time = datetime.now()

        print(current_time, server, status)

        with open("log.csv", "a") as file:
            writer = csv.writer(file)
            writer.writerow([current_time, server, status])

    time.sleep(10)