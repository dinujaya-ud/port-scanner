import socket
import termcolor


def scan_port(ipaddress, port):
        sock = socket.socket()
        sock.connect((ipaddress, port))

