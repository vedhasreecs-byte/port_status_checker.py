import socket

def check_port_status(host, port):
    # Create a TCP socket (AF_INET = IPv4, SOCK_STREAM = TCP)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Set a timeout so the script doesn't hang on filtered/unresponsive ports
    sock.settimeout(2.0)

    try:
        # connect_ex returns 0 if the connection succeeds (port is open)
        result = sock.connect_ex((host, port))
        if result == 0:
            return "OPEN"
        else:
            return "CLOSED"
    except socket.gaierror:
        return "ERROR: Hostname could not be resolved."
    except socket.error:
        return "ERROR: Could not connect to server."
    finally:
        sock.close()

def main():
    print("--- Port Status Checker ---")
    target = input("Enter target IP address or hostname (default: 127.0.0.1): ").strip()
    if not target:
        target = "127.0.0.1"

    try:
        port = int(input("Enter port number to check (1-65535): ").strip())
        if not (1 <= port <= 65535):
            print("Error: Port number must be between 1 and 65535.")
            return
    except ValueError:
        print("Error: Please enter a valid numeric port.")
        return

    print(f"\nScanning {target} on port {port}...")
    status = check_port_status(target, port)
    print(f"Result: Port {port} on {target} is {status}.")

if __name__ == "__main__":
    main()
