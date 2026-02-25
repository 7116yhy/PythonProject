str1 = "itehma"
str2 = "hello"
str3 = "worldll"

#定义一个计数
count = 0
for i in str1:
    count += 1
print(f"字符串{str1}的长度是{count}。")
print("-----------------------")
def count_str(str):
    count = 0
    for i in str:
        count += 1
    return count

print(f"字符串{str2}的长度是{count_str(str2)}。")
print(f"字符串{str3}的长度是{count_str(str3)}。")