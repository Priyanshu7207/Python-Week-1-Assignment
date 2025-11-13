num = float(input("Enter a decimal number: "))
int_part = int(num)
temp = num
string_num = ""
string_num = string_num + f"{temp}"

# Display all
print("Original float:", num)
print("Converted to integer:", int_part)
print('Converted to string: "' + string_num + '"')
