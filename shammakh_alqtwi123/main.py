from log_parser import parse_logs
from brute_force_detector import detect_bruteforce
from ip_blocker import block_ips
from report_generator import generate_report


def main():
    log_file = "sample_logs/access.log"

    # قراءة السجلات
    logs = parse_logs(log_file)

    # كشف هجوم Brute Force
    suspicious_ips = detect_bruteforce(logs)

    if suspicious_ips:
        block_ips(suspicious_ips)
        generate_report(suspicious_ips)
        print("⚠️ Brute force detected. Report generated.")
    else:
        print("✅ No suspicious activity found.")


# تشغيل البرنامج مباشرة
main()