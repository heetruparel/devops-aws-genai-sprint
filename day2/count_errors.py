error_count = 0

with open("server.log", "r") as log_file:
    for line in log_file:
        if "ERROR" in line:
            error_count += 1
            print("Found:", line.strip())

print("Total ERROR lines:", error_count)
