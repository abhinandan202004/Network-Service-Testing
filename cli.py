import argparse
from main import run_tests

def main():
    parser = argparse.ArgumentParser(description="Network Test Framework")

    parser.add_argument(
        "--config",
        default="config/targets.json",
        help="Path to config file"
    )

    parser.add_argument(
        "--logs",
        default="logs/system.log",
        help="Path to log file"
    )

    parser.add_argument(
        "--output",
        default="reports/report.json",
        help="Output report file"
    )

    args = parser.parse_args()

    run_tests(args.config, args.logs, args.output)

if __name__ == "__main__":
    main()