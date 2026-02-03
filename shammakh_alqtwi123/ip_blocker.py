def block_ips(ips):
    try:
        with open("output/blocked_ips.txt", "w") as file:
            for ip in ips:
                file.write(f"Blocked IP (simulation): {ip}\n")
    except Exception as e:
        print(f"Error writing blocked IPs: {e}")