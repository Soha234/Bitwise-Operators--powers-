def power4(num):
    powerValue = 0

    if (num & (~ (num - 1)) == num):

        while (num > 1):
            num >>= 1
            powerValue += 1
        
        if (powerValue % 2 == 0):
            return True
        else:
            return False
        
n = int(input("Enter a number: "))

if (power4(n)):
    print(f"The number {n} is a power of 4")
else:
    print(f"The number {n} is not a power of 4")