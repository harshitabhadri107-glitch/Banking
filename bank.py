name=input("enter the customer name:")
balance=float(input("enter the initial balance:"))
deposit=float(input("enter the deposit amount:"))
balance=balance+deposit
withdraw=float(input("enter the withdraw amount:"))
balance=balance-withdraw
if balance-withdraw>=2000:
    balance=balance-withdraw
    print("withdraw successful")
else:
    print("withdraw unsuccessful")
print("/n----Account Details----")
print("Customer Name:",name)
print("Current Balance:",balance)
