from collections import defaultdict

def detect_bruteforce(logs, threshold=3):
    attempts = defaultdict(int)
    suspicious_ips = []

    for ip, status in logs:
        if status == '401':
            attempts[ip] += 1

    for ip, count in attempts.items():
        if count >= threshold:
            suspicious_ips.append(ip)

    return suspicious_ips