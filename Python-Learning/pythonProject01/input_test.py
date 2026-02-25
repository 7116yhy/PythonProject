"""input("请输入一个数字:")
print("你输入的数字是:", input())"""

"""print("输入你的名字：")
name = input()
print("你是：%s" % name)"""

"""input("请输入你的年龄：")
age = input()
print("你今年%s岁了" % age)"""

#布尔类型
bool_1 = True
bool_2 = False
print(f"bool_1的内容是:{bool_1}，类型是:{type(bool_1)}")
print(f"bool_2的内容是:{bool_2},类型是:{type(bool_2)}")
#比较运算符
num1 = 11
num2 = 10
print(f"%s==%s的结果是:{num1==num2}" % (num1, num2))


if num1 > num2:
    print(f"{num1}大于{num2}")

print("---------------------------------")

"""print(f"欢迎来到黑马儿童乐园，儿童免费，成人收费！")
age = int(input("请输入你的年龄："))
if age < 18:
    print("你还未成年，请在成人陪同下进入乐园！")
else:
    print("已成年，请付费10元")
    print("欢迎进入乐园！")"""

print("---------------------------------")


"""height = int(input("请输入你的身高(cm)："))
vip_level = int(input("请输入你的会员等级(1-5)："))
if height < 120:
    print("你身高不足120cm，可以免费")
elif vip_level >3:
    print("你是会员，可以享受高级会员权益")
else:
    print("你是普通会员，可以享受普通会员权益")"""

print("---------------------------------")

#猜数字
"""num = 9
guess_num = int(input("请输入你猜的数字："))
while guess_num != num:
    if guess_num < num:
        print("你猜的数字小了，请再试一次！")
        guess_num = int(input("请输入你猜的数字："))
    elif guess_num > num:
        print("你猜的数字大了，请再试一次！")
        guess_num = int(input("请输入你猜的数字："))

print("恭喜你，猜对了！")"""


import random

#随机数
"""num = random.randint(1, 10) #randit函数返回一个随机整数，范围在1到10之间
guess_num = int(input("请输入你猜的数字："))
while guess_num != num:
    if guess_num < num:
        print("你猜的数字小了，请再试一次！")
        guess_num = int(input("请输入你猜的数字："))
    elif guess_num > num:
        print("你猜的数字大了，请再试一次！")
        guess_num = int(input("请输入你猜的数字："))

print("恭喜你，猜对了！")"""

"""#使用while求sum
sum = 0
i = 1
while i <= 100:
    sum += i
    i += 1
print(f"1到100的和是:{sum}")
#使用for求sum
sum = 0
for i in range(1, 101):
    sum += i;
print(f"1到100的和是:{sum}")"""


print("hello")
print("world")
print("hello ", end='')
print("world")

#九九乘法表
for i in range(1,10):
    #内层循环控制行
    for j in range(1,i+1):
        #外层循环控制列
        print(f"{i}*{j}={i*j}", end='\t')
    print()







