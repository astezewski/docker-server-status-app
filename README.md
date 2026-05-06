#  Server Status Monitoring Dashboard

A lightweight, fully containerized monitoring solution. It continuously pings a predefined list of servers and displays their real-time status (ONLINE/OFFLINE) on an auto-refreshing web dashboard.

##  Architecture

This project utilizes a multi-container Docker architecture:
* **Worker Container (Python):** A custom image (`astezewski/server-status-app`) that runs a background script. It reads target IP addresses, executes ICMP pings every 10 seconds, and generates an HTML log file.
* **Web Container (Nginx):** A lightweight Alpine-based web server that mounts a shared volume with the Python container to serve the generated HTML dashboard.

##  Quick Start

You don't need to install Python, Nginx, or any dependencies on your local machine. All you need is **Docker**.

1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com/astezewski/docker-server-status-app.git
   cd docker-server-status-app.git
2. Start the monitoring environment in detached mode:
   ```bash
   docker compose up -d
3. Open your web browser and navigate to:
   ```bash
   http://localhost:8080
    ```
##  How it works

The dashboard features a "Terminal-style" UI. It automatically refreshes every 10 seconds to fetch the latest ping results from the Python worker. The communication between the script and the web server is handled seamlessly via Docker Bind Mounts / Shared Volumes.

##  Cleanup

To stop the dashboard and remove the containers, run:
   ```bash
   docker compose down