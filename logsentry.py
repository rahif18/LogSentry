import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "logfile",
    nargs="?",
    default="sample_auth.log",
    help="Path to the log file"
)

args = parser.parse_args()
import re

logs = []
malformed_count = 0
total_lines = 0

pattern = (
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"user=(?P<username>\w+) "
    r"ip=(?P<ip>[\d.]+) "
    r"status=(?P<status>SUCCESS|FAILED)"
)

with open(args.logfile, "r") as file:
    for line in file:
        total_lines += 1
        match = re.fullmatch(pattern, line.strip())

        if match:
            logs.append(match.groupdict())
        else:
            malformed_count += 1

success_count = 0
failed_count = 0

for log in logs:
    print(log)

    if log["status"] == "SUCCESS":
        success_count += 1
    elif log["status"] == "FAILED":
        failed_count += 1

print("\n--- LogSentry Summary ---")
print("Total Lines:", total_lines)
print("Valid Logs:", len(logs))
print("Successful Logins:", success_count)
print("Failed Logins:", failed_count)
print("Malformed Logs:", malformed_count)
