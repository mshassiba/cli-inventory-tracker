import logging
import os

LOG_DIR = "logs"
LOG_FILE = "inventory.log"

# create logs directory if it doesn't exist
os.makedirs(LOG_DIR, exist_ok=True)

log_path = os.path.join(LOG_DIR, LOG_FILE)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(log_path),
    ]
)

logger = logging.getLogger("inventory")