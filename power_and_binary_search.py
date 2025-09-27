# Recursions

# Power function

# Normal solution
# def power(x,n):
#     if x == 0 and n <= 0:
#         raise ValueError("0 cannot be raised to a non-positive power")
#     if(n == 0):
#         return 1
#     if(n < 0):
#         return 1 / power(x, -n)
#     return x * power(x, n-1)

# Enhanced solution
def power(x,n):
    if x == 0 and n <= 0:
        raise ValueError("0 cannot be raised to a non-positive power")
    if(n == 0):
        return 1
    if(n < 0):
        return 1 / power(x, -n)
    else:
        y = power(x, n//2)
        if(n%2 == 0):
            return y * y
        return x * y * y
 

#___________________________________________________________________________#


# Normal binary search

# def binary_search(A, key,  l, r):
#     if(l > r):
#         return False
#     m = (l+r)//2
#     if(A[m] == key):
#         return m
#     if(A[m] < key):
#         return binary_search(A, key, m+1 , r)
#     return binary_search(A, key, l , m-1)
    

# binary search in sorted rotated array (without duplicates)

def binary_search(A, key,  l, r):
    if(l > r):
        return -1
    m = (l+r)//2
    if(A[m] == key):
        return m
    if (A[l] <= A[m]):
        if(A[l] <= key and key <= A[m]):
            return binary_search(A, key, l , m-1)
        return binary_search(A, key, m+1 , r)
    else:
        if(A[m] <= key and key <= A[r]):
            return binary_search(A, key, m+1 , r)
        return binary_search(A, key, l , m-1)

# main function
def main():
    while(True):
        print("choose one option: ")
        print("1. Power function")
        print("2. Binary search")
        print("3. Exit")
        choice = int(input("enter choice: "))
        print()
        if(choice == 1):
            x = int(input("enter x: "))
            n = int(input("enter n: "))
            print(power(x,n))
        elif(choice == 2):
            A = [int(x) for x in input("enter array elements: ").split()]
            key = int(input("enter key: "))
            print("index of key is: ", binary_search(A, key, 0, len(A)-1))
        elif(choice == 3):
            break
        else:
            print("invalid choice. try again ...")
        print()

if __name__ == "__main__":
    main()