import tkinter as tk
import socket
import time
import subprocess


#Check Internet Connection
def check_connection():
    try:
        start=time.perf_counter()

        with socket.create_connection(("1.1.1.1", 53),timeout=3):
            end = time.perf_counter()
            elapsed=(end-start)*1000

            return (f"Internet connection is available\n"f"Connection time: {elapsed:.2f} ms","green")

    except OSError:
        return "Internet connection is unavailable", "red"


#Ping Test
def ping_test():
    try:
        ping_result = subprocess.run(
            ["ping", "-n", "4", "youtube.com"],
            capture_output=True,
            text=True,
            timeout=10
        )

        if ping_result.returncode == 0:
            return ping_result.stdout, "green"
        else:
            return ping_result.stdout or ping_result.stderr, "red"

    except subprocess.TimeoutExpired:
        return "Ping request timed out", "red"

    except OSError:
        return "Unable to execute ping command", "red"


# 3. DNS Lookup
def dns_lookup(domain):
    try:
        domain = domain.strip()

        if not domain:
            return None

        return socket.gethostbyname(domain)

    except socket.gaierror:
        return None


# 4. Local IP Information
def local_ip_info():
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)

        return (
            f"Hostname: {hostname}\nLocal IP: {ip_address}",
            "green"
        )

    except OSError:
        return "Unable to retrieve local IP information", "red"


# 5. Traceroute
def traceroute():
    try:
        trace_result = subprocess.run(
            ["tracert", "-d", "-h", "15", "google.com"],
            capture_output=True,
            text=True,
            timeout=60
        )

        if trace_result.returncode == 0:
            return trace_result.stdout, "green"
        else:
            return trace_result.stdout or trace_result.stderr, "red"

    except subprocess.TimeoutExpired:
        return "Traceroute timed out", "red"

    except OSError:
        return "Unable to execute traceroute", "red"


# 6. Main GUI
def main():
    window = tk.Tk()

    window.title("NetCheck")
    window.geometry("800x600")

    # Heading
    heading = tk.Label(
        window,
        text="NetCheck",
        font=("Arial", 30, "italic")
    )
    heading.pack()

    welcome = tk.Label(
        window,
        text="Simple Network Diagnostic Tool",
        font=("Arial", 12, "italic")
    )
    welcome.pack()

    # Domain input
    domain_label = tk.Label(
        window,
        text="Enter a domain name:",
        font=("Arial", 12)
    )
    domain_label.pack()

    domain_entry = tk.Entry(
        window,
        font=("Arial", 14),
        width=30
    )
    domain_entry.pack()

    # Result display
    result = tk.Label(
        window,
        text="Choose a network diagnostic option",
        font=("Arial", 12),
        fg="blue",
        wraplength=750,
        justify="left"
    )
    result.pack(pady=10)

    # Display helper
    def display_result(output):
        message, color = output
        result.config(text=message, fg=color)

    # Internet button
    button = tk.Button(
        window,
        text="Check Connection",
        command=lambda: display_result(check_connection())
    )
    button.pack(pady=5)

    # Ping button
    ping_button = tk.Button(
        window,
        text="Ping YouTube",
        command=lambda: display_result(ping_test())
    )
    ping_button.pack(pady=5)

    # DNS button
    def run_dns():
        ip_address = dns_lookup(domain_entry.get())

        if ip_address:
            display_result((f"IP Address: {ip_address}", "green"))
        else:
            display_result(("Could not resolve domain name.", "red"))

    dns_button = tk.Button(
        window,
        text="DNS Lookup",
        command=run_dns
    )
    dns_button.pack(pady=5)

    # Local IP button
    local_ip_button = tk.Button(
        window,
        text="Local IP Information",
        command=lambda: display_result(local_ip_info())
    )
    local_ip_button.pack(pady=5)

    # Traceroute button
    trace_button = tk.Button(
        window,
        text="Traceroute",
        command=lambda: display_result(traceroute())
    )
    trace_button.pack(pady=5)

    window.mainloop()


if __name__ == "__main__":
    main()
