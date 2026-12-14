import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.stats import print_dashboard

if __name__ == "__main__":
    print(print_dashboard(target=5000))
