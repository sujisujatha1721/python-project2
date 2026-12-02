balance = int(input("Enter your account balance: "))
withdraw = int(input("Enter withdrawal amount: "))

if withdraw <= 0:
    print("Withdrawal amount must be greater than 0")

elif withdraw % 100 != 0:
    print("Amount must be multiple of 100")

elif withdraw > balance:
    print("Insufficient balance")

elif (balance - withdraw) < 1000:
    print("Minimum balance of Rs.1000 must remain")
    print("Withdrawal failed")

else:
    balance = balance - withdraw
    print("Withdrawal successful!")
    print("Withdrawn amount:", withdraw)
    print("Remaining balance:", balance)
