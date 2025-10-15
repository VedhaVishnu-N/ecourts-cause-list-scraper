import os
from reportlab.lib.pagesizes import A4

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

PAGE_WIDTH, PAGE_HEIGHT = A4
LEFT_MARGIN = 30
RIGHT_MARGIN = 30
MAX_TABLE_WIDTH = PAGE_WIDTH - LEFT_MARGIN - RIGHT_MARGIN
