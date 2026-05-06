#!/usr/bin/env python3

import subprocess
import sys
import platform

def ping_server(hostname):
    if platform.system().lower() == "windows":
        command = ["ping", "-n", "1", "-w", "2000", hostname]
    else:
        command = ["ping", "-c", "1", "-W", "2", hostname]

    try:
        result = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        if result.returncode == 0:
            print(f"[INFO] ONLINE: Server {hostname} is responding.")
        else:
            print(f"[ERROR] OFFLINE: Server {hostname} is unreachable!")

    except Exception as e:
        print(f"[ERROR] SYSTEM: Could not execute ping for {hostname}. Details: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
        print(f"Starting manual ping check for: {target}...\n")
        ping_server(target)
        
    else:
        file_path = "servers.txt"
        print(f"No target provided. Reading from '{file_path}'...\n")
        print("-" * 50)
        
        try:
            with open(file_path, "r") as file:
                for line in file:
                    server = line.strip()
                    if server:
                        ping_server(server)
                        
        except FileNotFoundError:
            print(f"[ERROR] SYSTEM: File '{file_path}' not found!")
            sys.exit(1)
            
        print("-" * 50)
        print("Ping check finished!")