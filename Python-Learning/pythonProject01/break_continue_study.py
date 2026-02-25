for i in range(1,6):
    print("语句1")
    continue
    print("语句2") # 不会执行

print("---------------------")

for i in range(1,6):
    print("语句1")
    for j in range(1,3):
        print("语句2")
        break
        print("语句3")
    print("语句4")