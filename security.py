import time
import sys

valid_pass = "123456789vuluandz"
attempts = 0

print("Verifying you own this file")
time.sleep(3)
print("If you own this file, you must try the test")

while True:
    enter = input("\nNow, enter access code: ")
    
    if enter == valid_pass:
        print("Verifying")
        time.sleep(3)
        print("Verifying complete")
        break
    else:
        attempts += 1
        print("You don't have permission to change this file")
        
        if attempts >= 5:
            print("Detected someone who steal this file")
            time.sleep(1)
            print("Encrypt this file")
            time.sleep(0.5)
            print("Encrypt complete")
            input("Press any key to close")
            break
            
        print(f"Remaining attempts: {5-attempts}")