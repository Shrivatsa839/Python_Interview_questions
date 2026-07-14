#capegemini interview question : take string from user and get the output as string with the number of characters in the string ,just next to repeated string
# def string_count(string):
#     count = {}
#     for char in string:
#         if char in count:
#             count[char] += 1
#         else:
#             count[char] = 1

#     result = ""
#     for char in count:
#         if char not in count:
#                 count[char] = 1
#         result += char + str(count[char])
#     print(count)
#     return result

# string = input("Enter a string: ")
# print("Output:", string_count(string))

def string_count(str1):
    str2=""
    for i in str1:
        if str1.count(i)>1:
         if i not in str2:
            str2+=i+str(str1.count(i))
    print(str1.count(i))
    return str2
final_string = input("Enter a string: ")
print(string_count(final_string))

