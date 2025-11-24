## Overview

"AuditZero" is a lightweight, Python-based vulnerability scanner designed to automate the initial phase of a penetration test. It combines **Port Scanning**, **Banner Grabbing**, and **Signature Matching** to identify outdated or vulnerable services running on a target machine.

Instead of manually checking each service version against CVE databases, AuditZero automates the process by comparing the grabbed service banners against a local flat-file database (`vulns.txt`) of known bad software versions.

## Features

-   **Banner Grabbing:** Connects to open ports and retrieves the "Welcome Message" (Banner) sent by services like FTP, SSH, and SMTP.
-   **Database Matching:** Compares the retrieved banner against a user-defined list of vulnerable software signatures.
-   **Automated Reporting:** Highlights critical vulnerabilities directly in the console output.
-   **Socket Timeout:** Includes error handling for unresponsive ports to speed up the scanning process.

## Requirements

-   Python 3.x
-   A text file named `vulns.txt` in the same directory (The Vulnerability Database).

## Setup & Usage

**1. Create the Database (`vulns.txt`)**
Create a text file and add names of vulnerable software versions you want to detect (one per line).
*Example Content:*
```text
vsftpd 2.3.4
FreeFloat Ftp Server
3Com 3CDaemon
Sami FTP Server 2.0.2
2. Configure Target Edit the vuln_scanner.py file to set the TARGET_IP and TARGET_PORTS.

Python

TARGET_IP = "192.168.1.5" # IP of your target (e.g., Metasploitable)
TARGET_PORTS = [21, 22, 80]
3. Run the Scanner

Bash

python vuln_scanner.py
4. Analyze Output If the scanner finds a match (e.g., the server is running vsftpd 2.3.4), it will alert you: [!!!] CRITICAL VULNERABILITY DETECTED: vsftpd 2.3.4

Limitations
Banner Dependence: This tool relies on the server truthfully reporting its version in the banner. Security-hardened servers often hide or spoof banners.

Database Scope: The tool is only as good as the vulns.txt file provided by the user.

Disclaimer
This tool is for educational purposes and authorized security auditing only. Scanning networks without permission is illegal.