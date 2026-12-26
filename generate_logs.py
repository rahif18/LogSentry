
from datetime import datetime, timedelta

users = ["admin", "rahul", "john", "alice", "guest"]

start_time = datetime(2026, 12, 24, 9, 0, 0)

with open("sample_auth.log", "w") as file:

    for i in range(50):
        timestamp = start_time + timedelta(seconds=i * 10)
        user = users[i % 5]
        ip = f"192.168.1.{10 + i % 5}"

        if i % 2 == 0:
            status = "SUCCESS"
        else:
            status = "FAILED"

        file.write(
            f"{timestamp} user={user} ip={ip} status={status}\n"
        )

    file.write("Invalid login record\n")
    file.write("Missing authentication details\n")

print("Sample log file created successfully!")
