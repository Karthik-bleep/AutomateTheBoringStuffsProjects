import pyperclip
import sys
password ={"email":"Karthik@123","google":"kscuber"}
if len(sys.argv)<2:
    print("Error")
    sys.exit()
account = sys.argv[1]
if account in password:
    print(password[account])
    pyperclip.copy(password[account])
