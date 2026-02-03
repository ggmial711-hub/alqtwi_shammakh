def parse_logs(file_path):
    logs = []
    try:
        with open(file_path, 'r') as file:
            for line in file:
                parts = line.split()
                ip = parts[0]
                status_code = parts[-1]
                logs.append((ip, status_code))
    except Exception as e:
        print(f"Error reading log file: {e}")
    return logs