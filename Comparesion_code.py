def greaters(h,a,r):
    if r < h > a :
        return ("1st number is greater")
    elif h < a > r:
        return ("2nd number is greater")
    return ("3rd number is greater")

h = int(input("Enter 1st digit: "))
a = int(input("Enter 2nd digit: "))
r = int(input("Enter 3rd digit: "))
g = greaters(h,a,r)
print(g) 
        