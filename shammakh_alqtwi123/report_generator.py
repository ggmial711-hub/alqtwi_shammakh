def generate_report(ips):
    try:
        with open("output/alerts.txt", "w") as file:
            file.write("Brute Force Attack Report\n")
            file.write("==========================\n")
            for ip in ips:
                file.write(f"Suspicious IP detected: {ip}\n")
    except Exception as e:
        print(f"Error generating report: {e}")