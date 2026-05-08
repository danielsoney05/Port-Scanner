"""
------ Python Port Scanner ------
REQUIREMENTS:

1. Should be able to pass an IP address as a command-line argument. (1.5 marks)

2. Scan only ports 80,443, 22,25 and 53. (1.5 marks)

3. Set a default timeout for port response to be 0.1 second (100ms). (1.5 marks)

4. A port is considered to be open when the connection is established, else an exception is raise. Use try...catch to catch the exception. (1.5 marks)

5. Print the open ports for the given IP address. (4 marks)

"""

import socket 
import sys

PORTS_TO_SCAN = [80, 443, 22, 25, 53]
TIMEOUT = 0.1

def scan_port(ip, port):
    try: 
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(TIMEOUT)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0
    except socket.error as e:
        return False

def main():
    if len(sys.argv) != 2:
        print("Usage: python port_scanner.py (*ip_address*)")
        sys.exit();
    
    ip = sys.argv[1]
    open_ports = []

    print(f"Scanning: {ip}")
    print(f"Checking Ports: {PORTS_TO_SCAN}")
    print("------------------------------------------------")
    
    for port in PORTS_TO_SCAN:
        try:
            if scan_port(ip, port):
                open_ports.append(port)
                print(f"Port {port} is open!")
            else:
                raise ConnectionRefusedError(f"Port {port} is closed or filtered")
        except ConnectionRefusedError:
            print("Port is closed.")
        except socket.timeout:
            print(f"Port {port} timed-out")
        except socket.error as e: 
            print(f"Port {port}: error {e}")

    print("------------------------------------------------")
    print(f"Open ports on {ip}: {open_ports}")

if __name__ == "__main__":
    main()