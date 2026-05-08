def analyze_logs(file_path):
    errors = []

    try:
        with open(file_path, "r") as file:
            for line in file:
                if "ERROR" in line or "CRITICAL" in line:
                    errors.append(line.strip())

    except FileNotFoundError:
        print(f"Log file not found: {file_path}")

    return errors