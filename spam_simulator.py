import time

accounts = [
    "Teacher_Test_1",
    "Teacher_Test_2",
    "Teacher_Test_3"
]

message = "School project DM test"

print("Fast DM Simulation Started")

for i in range(30):
    account = accounts[i % len(accounts)]
    print(f"Message {i+1}: {account} - {message}")
    time.sleep(0.4)

print("Testing Completed!")
print("No real Instagram messages sent.")
