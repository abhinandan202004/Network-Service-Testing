import json
from modules.network import ping_host, check_port
from modules.api_test import test_api
from modules.log_analyzer import analyze_logs
from modules.reporter import generate_report

def run_tests(config_path, log_path, report_path):
    with open(config_path) as f:
        config = json.load(f)

    results = []

    for target in config["targets"]:
        result = {
            "host": target["host"],
            "ping": ping_host(target["host"]),
            "port_open": check_port(target["host"], target["port"]),
            "api_test": test_api(target["api"]),
            "log_errors": analyze_logs(log_path)
        }

        results.append(result)

    generate_report(results, report_path)
    print("Testing completed.")

if __name__ == "__main__":
    run_tests("config/targets.json", "logs/system.log", "reports/report.json")