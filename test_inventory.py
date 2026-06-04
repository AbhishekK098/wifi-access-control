from inventory import  save_inventory, load_inventory

sample_devices = [
    {
        "ip": "192.168.1.10",
        "mac": "AA:BB:CC:DD:EE:FF"
    }
]
save_inventory(sample_devices)

print(load_inventory())