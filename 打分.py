# 提示用户输入一个分数
score = int(input("请输入一个分数（0-100）: "))

# 根据分数判断等级
if 85 <= score <= 100:
    print("优秀")
elif 75 <= score < 85:
    print("良好")
elif 60 <= score < 75:
    print("及格")
else:
    print("不及格")
input("按回车键退出...")