"""Configuration file for the Customer Intelligence Platform screenshot and GIF generators."""

import os

def get_base_dir():
    """Get the project base directory, whether running from src/ or project root."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir.endswith('/src'):
        # Running from src directory
        return os.path.dirname(current_dir)
    elif os.path.exists(os.path.join(current_dir, 'src')):
        # Running from project root
        return current_dir
    else:
        # Fallback: assume we're in src
        return os.path.dirname(current_dir)

BASE_DIR = get_base_dir()

# Browser settings
VIEWPORT_WIDTH_CROPPED = 1920
VIEWPORT_HEIGHT_CROPPED = 1800
VIEWPORT_WIDTH_FULL = 3840
VIEWPORT_HEIGHT_FULL = 2400

# Timeout settings (in milliseconds)
PAGE_LOAD_TIMEOUT = 3000
PAGE_LOAD_TIMEOUT_FULL = 2000

# Cropping settings
CROP_PADDING_PRIMARY = 20
CROP_PADDING_FALLBACK = 30

# GIF animation settings
GIF_FRAME_COUNT = 4
GIF_FRAME_DURATION = 100  # milliseconds
GIF_QUALITY = 95
GIF_OPTIMIZATION = True

# Animation timing (in frame units, 100ms each)
ANIMATION_CLEAN_STATE = 10      # 1.0 second
ANIMATION_POPUP_OPEN = 15       # 1.5 seconds
ANIMATION_SCROLL_DOWN = 15      # 1.5 seconds
ANIMATION_POPUP_CLOSE = 10      # 1.0 second
ANIMATION_RETURN_START = 5      # 0.5 seconds

# File settings
INPUT_HTML_FILE = os.path.join(BASE_DIR, "input", "sample_customer_platform.html")
OUTPUT_PNG_FILE = os.path.join(BASE_DIR, "output", "sample_customer_platform.png")
OUTPUT_GIF_FILE = os.path.join(BASE_DIR, "output", "sample_customer_platform.gif")
TEMP_DIR = os.path.join(BASE_DIR, "output", "temp")
TEMP_FRAME_PREFIX = os.path.join(TEMP_DIR, "temp_frame")
GIF_FRAME_PREFIX = os.path.join(TEMP_DIR, "gif_frame")

# CSS selectors
PLATFORM_CONTAINER_SELECTOR = ".platform-container"
BODY_SELECTOR = "body"

# Encoding
DEFAULT_ENCODING = "utf-8"
