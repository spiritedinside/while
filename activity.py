# password_simulator.py
print("=== Password Entry Simulator ===")

password = "coolcalc"
attempts = 0
user_input = input("Enter your password: ")

while user_input != password and attempts < 2:
    attempts += 1
    print("incorrect password.")
    password = input("Enter your password: ")

if  user_input == password:
    print("Access Granted ✅")
else:
    print("Access Denied 🚫")