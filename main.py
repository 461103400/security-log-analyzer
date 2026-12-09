from collections import Counter

with open("logs.txt", "r") as file:
    logs = file.readlines()

total_attempts = 0
successful_attempts = 0
failed_attempts = 0

ip_addresses = []
failed_users = []

for line in logs:
    line = line.strip()

    if not line:
        continue

    parts = [item.strip() for item in line.split(",")]

    if len(parts) != 4:
        continue

    date, username, ip, status = parts

    total_attempts += 1
    ip_addresses.append(ip)

    if status == "SUCCESS":
        successful_attempts += 1

    elif status == "FAIL":
        failed_attempts += 1
        failed_users.append(username)

most_repeated_ip = Counter(ip_addresses).most_common(1)[0][0]

suspicious_users = []

for user, count in Counter(failed_users).items():
    if count >= 3:
        suspicious_users.append(user)

unique_ips = len(set(ip_addresses))

print("Total Attempts:", total_attempts)
print("Successful Attempts:", successful_attempts)
print("Failed Attempts:", failed_attempts)
print("Most Repeated IP:", most_repeated_ip)
print("Suspicious Users:", ", ".join(suspicious_users))
print("Unique IP Addresses:", unique_ips)
