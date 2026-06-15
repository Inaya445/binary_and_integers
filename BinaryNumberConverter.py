print("This program converts integers into binary numbers.")
numeric = int(input("Enter a positive integer : "))
BinaryDigits = ""
while True : 
    remainder = numeric%2
    BinaryDigits = str(remainder) + BinaryDigits
    numeric = numeric//2
    if numeric==0 : 
        break
print(BinaryDigits)


print("This program converts binary numbers into integers.")
binary = input("Enter a binary number : ")
NumericDigits = 0
index = 0
while index < len(binary) : 
    NumericDigits = NumericDigits*2 + int(binary[index])
    index = index + 1
print(NumericDigits)