import socket
import os
import sys

# --- Configuration ---
# The file containing a list of known vulnerable software banners.
# Format: Software Name (e.g., "vsftpd 2.3.4")
VULN_DB_FILE = "vulns.txt"

def ret_banner(ip, port):
    """
    Connects to a specific port and grabs the service banner.
    Banner is the text message a service sends upon connection.
    """
    try:
        s = socket.socket()
        s.settimeout(2) # Don't wait forever if port is unresponsive
        
        s.connect((ip, port))
        
        banner = s.recv(1024)
        
        return banner.decode().strip()
    except Exception:
        return None

def check_vulnerabilities(banner, filename):
    """
    Reads the vulnerability database file line by line
    and checks if any known vulnerability exists in the captured banner.
    """
    try:
        with open(filename, "r") as f:
            for line in f.readlines():
                vuln = line.strip()
                if vuln in banner:
                    return vuln
    except FileNotFoundError:
        print("[-] Error: Vulnerability database file not found!")
        sys.exit(1)
    
    return None

def scan_target(target_ip, ports):
    """
    Main scanning logic. Iterates through ports, grabs banners,
    and checks against the database.
    """
    print(f"\n[*] Starting AuditZero Scan on {target_ip}...\n")
    
    for port in ports:
        print(f"[*] Checking Port {port}...", end=" ")
        
        # Step 1: Get the Banner
        banner = ret_banner(target_ip, port)
        
        if banner:
            print(f"[OPEN]")
            print(f"    -> Service Banner: {banner}")
            
            # Step 2: Analyze the Banner
            vulnerability = check_vulnerabilities(banner, VULN_DB_FILE)
            
            if vulnerability:
                print(f"    [!!!] CRITICAL VULNERABILITY DETECTED: {vulnerability}")
                print(f"    [!!!] Recommendation: Update this service immediately.")
            else:
                print(f"    [+] No known vulnerabilities found in database.")
        else:
            print("[No Banner / Closed]")

# --- Main Execution ---
if __name__ == "__main__":
    # Check if the database file exists
    if not os.path.isfile(VULN_DB_FILE):
        print("[-] Error: 'vulns.txt' file is missing.")
        print("[-] Please create it and add vulnerable banners (e.g., 'FreeFloat Ftp Server').")
        sys.exit(1)

    # In a real tool, these would be CLI arguments.
    # For this demo, you can change the IP here.
    # scanmap.nmap.org is a safe target for testing scanning logic,
    # OR use your local Metasploitable VM IP.
    TARGET_IP = "192.168.1.105" 
    
    # List of ports to check (FTP, SSH, Telnet, HTTP)
    TARGET_PORTS = [21, 22, 23, 80]

    scan_target(TARGET_IP, TARGET_PORTS)