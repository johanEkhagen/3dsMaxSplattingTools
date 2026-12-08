import sys
import importlib
from pathlib import Path

# --------------------------------------------------
# Setup paths
# --------------------------------------------------

SRC_DIR = Path(__file__).parent

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# --------------------------------------------------
# Import modules
# --------------------------------------------------

import exportCSV
import ui_tools
import ui

# --------------------------------------------------
# Reload modules
# --------------------------------------------------

importlib.reload(exportCSV)
importlib.reload(ui_tools)
importlib.reload(ui)

print("SplattingTools loaded")

# --------------------------------------------------
# Start UI
# --------------------------------------------------

ui.show_ui()