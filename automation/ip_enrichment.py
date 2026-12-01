import csv
import sys
import ipaddress

LAB_ASSETS = {
    "192.168.56.1": "Approved Management Host",
    "192.168.56.10": "Ubuntu SIEM Server",
    "192.168.56.20": "Kali Simulation Host"
}

with open("feeds/feodo_ips.txt") as file:
    iocs = {
        line.strip()
        for line in file
        if line.strip() and not line.startswith("#")
    }


def enrich_ip(ip):
    try:
        address = ipaddress.ip_address(ip)
    except ValueError:
        return "Invalid IP address"

    if ip in LAB_ASSETS:
        return LAB_ASSETS[ip]

    if not address.is_global or address.is_multicast:
        return "Non-public or special-use IP"

    if ip in iocs:
        return "Feodo Tracker IOC match"

    return "Not listed in Feodo Tracker"


if len(sys.argv) > 1:
    addresses = set(sys.argv[1:])
else:
    addresses = set()

    with open("results/attack_timeline.csv") as file:
        for event in csv.DictReader(file):
            for field in ["Source IP", "Destination IP"]:
                ip = event.get(field)

                if ip and ip != "N/A":
                    addresses.add(ip)

print("=== IP Threat Intelligence ===")
print("Feed entries:", len(iocs))

if not addresses:
    print("No IP addresses recorded.")

for ip in sorted(addresses):
    print(ip, ":", enrich_ip(ip))
