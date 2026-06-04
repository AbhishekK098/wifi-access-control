from scapy.all import ARP, Ether, srp
from inventory import save_inventory
from detector import detect_new_devices

def scan_network(netwok_range):
    arp_request = ARP(pdst=netwok_range)
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = broadcast / arp_request
    answered = srp(packet, timeout=3, verbose=False)[0]

    devices = []

    for sent, received in answered:
      #  devices.append({"ip": received.psrc, 
       #"mac": received.hwsrc})
       devices.append({
        "ip": received.psrc.strip(),
        "mac": received.hwsrc.upper().strip()
       })

    return devices



def main():
    print("Starting Network Scan...")

    network = "192.168.1.0/24"

    devices = scan_network(network)
    print("\n Discoverred Devices")
    print("=" * 50)

    for device in devices:
        print(f"IP: {device['ip']}")
        print(f"MAC : {device['mac']}")
        print("-" * 50)

    print(f"\nTotal Devices Found: {len(devices)}")

    save_inventory(devices)

    new_devices = detect_new_devices(devices)
    print("\nDetection Results")
    print("=" * 50)

    if not new_devices:
        print("No unauthorized devices detected.")

    else:
        print("New devices detected:\n")

        for devices in new_devices:
            print(f"IP : {devices['ip']}")
            print(f"MAC : {devices['mac']}")
            print("-" * 50)

    print("\nBaseline inventory saved.")

if __name__ == "__main__":
    main()