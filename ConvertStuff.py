print("Input the number")
x = int(input())


binary = x
resultBinary = ""

octal = x
resultOctal = ""

hexadecimal = x
resultHexadecimal = ""

while binary > 0:
    resultBinary = str(binary % 2) + resultBinary
    binary = binary // 2

while octal > 0:
    resultOctal = str(octal % 8) + resultOctal
    octal = octal // 8

while hexadecimal > 0:
    remain = hexadecimal % 16
    match remain:
        case 10:
            char = "A"
        case 11:
            char = "B"
        case 12:
            char = "C"
        case 13:
            char = "D"
        case 14:
            char = "E"
        case 15:
            char = "F"
        case _:
            char = str(remain)
    resultHexadecimal = char + resultHexadecimal
    hexadecimal = hexadecimal // 16


print("Binary: " + resultBinary)
print("Octal: " + resultOctal)
print("Hexadecimal: " + resultHexadecimal)