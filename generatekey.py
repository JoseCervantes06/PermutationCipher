import random

def generatekey(n):
    key = list(range(1, n+1)) 

    for i in range(n):
        j = random.randint(0, n-1)

        temp = key[i]
        key[i] = key[j]
        key[j] = temp

    return key

def invertKey(key):
    n = len(key)
    inverse = [0] * n
    for i in range(n):
        value = key[i]
        inverse[value - 1] = i + 1
        
    return inverse


if __name__ == "__main__":
    n = int(input("Enter the number of elements in the key: "))
    key = generatekey(n)
    print("Generated key:", key)

    permutation = list(map(int, input("Enter the elements of the inverse key separated by spaces: ").split()))
    print("Generated inverse key:", invertKey(permutation))
