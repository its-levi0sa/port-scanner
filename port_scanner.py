import socket
from common_ports import ports_and_services

def get_open_ports(target, port_range, verbose=False):
    open_ports = []
    
    # 1. Validate Target and Get IP Address
    try:
        # Try to resolve the target to an IP address
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        # If resolution fails, check if the input looks like an IP address to return the correct error
        parts = target.split('.')
        is_ip_format = len(parts) == 4 and all(p.isdigit() for p in parts)
        
        if is_ip_format:
            return "Error: Invalid IP address"
        return "Error: Invalid hostname"

    # 2. Scan Ports
    # Iterate through the range of ports (inclusive of the last number)
    for port in range(port_range[0], port_range[1] + 1):
        # Create a new socket for each port check
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)  # Set a timeout (1 second is usually sufficient)
        
        # connect_ex returns 0 if the connection was successful (port is open)
        result = s.connect_ex((ip, port))
        if result == 0:
            open_ports.append(port)
        
        # Always close the socket after use
        s.close()

    # 3. Handle Verbose Output
    if verbose:
        # Attempt to get the hostname from the IP for the header
        host = None
        try:
            host, _, _ = socket.gethostbyaddr(ip)
        except socket.herror:
            host = None

        # Build the header string
        final_string = "Open ports for "
        if host:
            final_string += f"{host} ({ip})\n"
        else:
            final_string += f"{ip}\n"
        
        final_string += "PORT     SERVICE\n"
        
        # Build the list of ports and services
        for port in open_ports:
            # Get service name from the imported dictionary, default to 'unknown'
            service_name = ports_and_services.get(port, "unknown")
            # Format: Port (left-aligned, width 9) + Service Name
            final_string += "{:<9}{}\n".format(port, service_name)
        
        return final_string.strip()  # Remove the trailing newline

    return open_ports