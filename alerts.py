import logging

def setup_logging():
    logging.basicConfig(
        filename="logs/monitor.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

def log_new_device(device):
    logging.warning(
        f"NEW DEVICE DETECTED |"
        f"IP={device['ip']} |"
        f"MAC={device['mac']}"
    )