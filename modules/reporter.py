# modules/reporter.py

import json

def generate_report(results, path):
    with open(path, "w") as f:
        json.dump(results, f, indent=4)