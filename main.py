import json
from modules.network import ping_host, check_port
from modules.api_test import test_api
from modules.log_analyzer import analyze_logs
from modules.reporter import generate_report

with open("config/targets.json") as f:
    config = json.load(f)

results = []

for target in config["targets"]:
    host = target["host"]
    port = target["port"]
    api = target["api"]

    result = {
        "host": host,
        "ping": ping_host(host),
        "port_open": check_port(host, port),
        "api_test": test_api(api),
        "log_errors": analyze_logs("logs/system.log")
    }

    results.append(result)

generate_report(results, "reports/report.json")

print("Testing completed.")