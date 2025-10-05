'''
Finding if the num is a power of 2
'''

def power2(num):
    if num <= 0:
        return False
    return (num & (num - 1)) == 0

n = int(input("Enter a number: "))
if power2(n):
    print(f"The number {n} is a power of 2")
else:
    print(f"The number {n} is not a power of 2")