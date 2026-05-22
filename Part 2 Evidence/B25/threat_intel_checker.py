# B25 Threat Intelligence Module
# This program checks IP addresses against a local threat intelligence feed.

def load_file(filename):
    items = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line != "":
                items.append(line)

    return items


def main():
    threat_feed = load_file("threat_feed.txt")
    ips_to_check = load_file("ips_to_check.txt")

    results = []

    print("Threat Intelligence Scan Results")
    print("--------------------------------")

    for ip in ips_to_check:
        if ip in threat_feed:
            result = f"[ALERT] {ip} is listed as suspicious."
        else:
            result = f"[OK] {ip} was not found in the threat feed."

        print(result)
        results.append(result)

    with open("scan_report.txt", "w") as report:
        report.write("Threat Intelligence Scan Report\n")
        report.write("--------------------------------\n")

        for result in results:
            report.write(result + "\n")

    print("\nScan complete. Results saved to scan_report.txt")


main()