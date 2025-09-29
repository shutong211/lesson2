# 定义一个空的任务清单
to_do_list = []

# 定义一个函数来显示菜单
def show_menu():
    print("\n任务清单管理")
    print("1. 添加新任务")
    print("2. 显示所有任务")
    print("3. 标记任务为已完成")
    print("4. 退出程序")

# 定义一个函数来添加新任务
def add_task():
    task = input("请输入新任务: ")
    to_do_list.append({"任务": task, "完成": False})
    print(f"任务 '{task}' 已添加！")

# 定义一个函数来显示所有任务
def show_tasks():
    if not to_do_list:
        print("当前没有任务！")
    else:
        print("\n任务列表:")
        for index, task in enumerate(to_do_list, start=1):
            status = "已完成" if task["完成"] else "未完成"
            print(f"{index}. {task['任务']} [{status}]")

# 定义一个函数来标记任务为已完成
def mark_task_completed():
    show_tasks()
    if to_do_list:
        try:
            task_number = int(input("请输入已完成任务的编号: "))
            if 1 <= task_number <= len(to_do_list):
                to_do_list[task_number - 1]["完成"] = True
                print(f"任务 '{to_do_list[task_number - 1]['任务']}' 已标记为完成！")
            else:
                print("无效的任务编号！")
        except ValueError:
            print("请输入有效的数字！")

# 主程序循环
while True:
    show_menu()
    choice = input("请选择操作 (1-4): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        mark_task_completed()
    elif choice == "4":
        print("程序已退出，再见！")
        break
    else:
        print("无效的选择，请输入 1-4！")