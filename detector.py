from inventory import load_inventory

def detect_new_devices(current_devices):
    known_devices = load_inventory()
    known_macs ={
        devices['mac']
        for devices in known_devices
    } 
    new_devices = []

    for devices in current_devices:
        if devices['mac'] not in known_macs:
            new_devices.append(devices)
    return new_devices