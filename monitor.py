from scanner import scan_network
from detector import detect_new_devices
from alerts import setup_logging, log_new_device
import logging




def main():
    setup_logging()

    logging.info("Monitoring scan started.")
    
    network = "192.168.1.0/24"

    print("Running Monitoring Scan ")
    devices = scan_network(network)

    new_devices = detect_new_devices(devices)

    print("\nDetection Results")
    print("-" * 50)

    if not new_devices:
        print("No unauthorized devices detected.")

        logging.info("No unauthorized devices detected.")

    else:
        print("Unauthorized devices detected:\n")

        for device in new_devices:
                print(f"IP : {device['ip']}")
                print(f"MAC : {device['mac']}")

                log_new_device(device)

                print("-" * 50)

if __name__ == "__main__":
    main()