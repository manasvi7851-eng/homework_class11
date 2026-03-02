num = int(input("Enter your number: "))
for i in range(num + 1):
    print(" "*(num-i),end = "")
    print("*"*i)