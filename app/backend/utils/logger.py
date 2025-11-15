# app/backend/utils/logger.py

import logging
import sys
from pathlib import Path

from colorama import Fore, Style, init

init(autoreset=True)  # Reset colors automatically

# Create logs folder
LOGS_DIR = Path(__file__).parent.parent / "logs"
LOGS_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE = LOGS_DIR / "edufusion_ai.log"


class ColoredFormatter(logging.Formatter):
    """
    Formatter for colored console output by log level.
    """

    COLORS = {
        "DEBUG": Fore.CYAN,
        "INFO": Fore.GREEN,
        "WARNING": Fore.YELLOW,
        "ERROR": Fore.RED,
        "CRITICAL": Fore.RED + Style.BRIGHT,
    }

    def format(self, record):
        color = self.COLORS.get(record.levelname, "")
        msg = super().format(record)
        return f"{color}{msg}{Style.RESET_ALL}"


# Create logger
logger = logging.getLogger("EduFusionAI")
logger.setLevel(logging.INFO)

if not logger.handlers:
    # Console handler with colors
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch_formatter = ColoredFormatter(
        "[%(asctime)s] [%(levelname)s] [%(filename)s:%(funcName)s] - %(message)s",
        "%Y-%m-%d %H:%M:%S",
    )
    ch.setFormatter(ch_formatter)

    # File handler (plain)
    fh = logging.FileHandler(LOG_FILE)
    fh.setLevel(logging.INFO)
    fh_formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(filename)s:%(funcName)s] - %(message)s",
        "%Y-%m-%d %H:%M:%S",
    )
    fh.setFormatter(fh_formatter)

    logger.addHandler(ch)
    logger.addHandler(fh)


# Helper functions for inline colored text in f-strings
class Color:
    RED = Fore.RED
    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    CYAN = Fore.CYAN
    MAGENTA = Fore.MAGENTA
    RESET = Style.RESET_ALL


# Usage examples:
# logger.info(f"Output: Created {Color.CYAN}{len(chunks)}{Color.RESET} chunks")
# logger.error(f"Failed processing {Color.RED}{filename}{Color.RESET}")
