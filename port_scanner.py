import socket
import termcolor


def scan_port(ipaddress, port):
    try:
        sock = socket.socket()
        sock.connect((ipaddress, port))
        print("[+] Port Opened " + str(port))
        sock.close()
    except:
        print("[-] Port Closed " + str(port))

targets = input("[*] Enter Target To Scan: ")
ports = input("[*] Enter Ports to Scan: ")