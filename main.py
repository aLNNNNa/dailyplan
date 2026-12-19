from utils.task_data import (
    load_tasks,
    create_task,
    save_tasks,
    complete_task,
    update_task,
    delete_task,
    get_current_progress,
    get_task_status,
    get_overdue_status,
)

from utils.validators import (
    format_time,
    get_input,
    get_positive_integer,
)
from datetime import date

tasks = load_tasks("data/tasks.json")

while True:
    print("===========DailyPlan===========")
    print(date.today())
    print()
    print("今日任务：")
    print("-------------------------------")

    for task_id, task in tasks.items():
        count = get_current_progress(task)
        status = get_task_status(task)

        if status == "active":
            print(f"[ ] {task['name']:<20} {task['cycle']:<8} {count}/{task['target']}{task['unit']}")

    print("\n已完成")
    print("--------------------------------")

    for task_id, task in tasks.items():
        status = get_task_status(task)

        if status == "completed":
            print(task["name"])

    print("\n逾期任务：")
    print("--------------------------------")

    for task_id, task in tasks.items():
        status = get_task_status(task)
        count = get_current_progress(task)

        if status == "overdue":
            print(f"{task['name']:<20} {task['cycle']:<8} {count}/{task['target']}{task['unit']}")
            if get_overdue_status(task):
                save_tasks(tasks,"data/tasks.json")
                break

    print("1. 完成任务")
    print("2. 查看任务详情")
    print("3. 修改任务")
    print("4. 删除任务")
    print("5. 添加任务")
    print("6. 退出")
    print("===============================")

    try:
        choice = input("请选择操作（1-6）：").strip()
    except (EOFError, KeyboardInterrupt):
        print("\n已退出程序。")
        break

    if choice == "1":
        found = False
        name = input("请输入完成的任务名称：")
        for task_id,task in tasks.items():
            if task["name"] == name:
                found = True
                break
        if found:
            result = complete_task(tasks,task_id)
            if result:
                save_tasks(tasks,"data/tasks.json")
        else:
            print("任务不存在")

            
    elif choice == "2":
        name = input("请输入想要查询的任务名称：")
        found = False   

        for task_id, task in tasks.items():
            if task["name"] == name:
                print("\n========== 任务详情 ==========\n") 

                print(f"任务名称    ：{task['name']}")
                print(f"任务周期    ：{task['cycle']}")
                print(f"目标次数    ：{task['target']} {task['unit']}")
                print(f"提醒时间    ：{task['reminder']}")
                print(f"每日截止    ：{task['deadline']}")
                print(f"创建日期    ：{task['create_date']}")
                print(f"开始日期    ：{task['start_date']}")
                print(f"结束日期    ：{task['end_date']}")  

                if task["completion_history"]:
                    print(f"完成记录    ：{', '.join(task['completion_history'])}")
                else:
                    print("完成记录    ：暂无") 

                if task["overdue_history"]:
                    print("逾期记录    ：")
                    for overdue in task["overdue_history"]:
                        print(f"日期：{overdue['date']}, 原因：{overdue['reason']}")

                else:
                    print("逾期记录    ：暂无")

                if task["overdue_completion_history"]:
                    print(f"逾期完成记录：{', '.join(task['overdue_completion_history'])}")
                else:
                    print("逾期完成记录：暂无")

                print("\n==============================\n") 

                found = True
                break   

        if not found:
            print("任务不存在！")
        

    elif choice == "3":
        while True:
            name = input("请输入你要修改的任务名称：")

            found = False

            for task_id,task in tasks.items():
                if task["name"] == name:
                    t_id = task_id
                    found = True
                    break

            if found:
                print("1.修改任务名称")
                print("2.修改目标次数")
                print("3.修改提醒时间")
                print("4.修改每日截止时间")
                print("5.返回")

                update_choice = input("请选择要修改的内容：")

                match update_choice:
                    case "1":
                        new_name = get_input("请输入新的任务名称（输入 q 取消）：")

                        if new_name is None:
                            print("已取消修改。")
                            continue

                        if not new_name:
                            print("任务名称不能为空！")
                            continue

                        duplicate = False

                        for task_id, task in tasks.items():
                            if task["name"] == new_name and task_id != t_id:
                                duplicate = True
                                break

                        if duplicate:
                            print("该任务名称已存在，请使用其他名称！")
                            continue

                        updated_task = {
                            "name": new_name
                        }

                    case "2":
                        new_target = get_positive_integer(
                            "请输入新的目标次数（输入 q 取消）："
                        )

                        if new_target is None:
                            print("已取消修改。")
                            continue

                        updated_task = {
                            "target": new_target
                        }

                    case "3":
                        new_reminder = format_time(
                            "请输入新的提醒时间（输入 q 取消）："
                        )

                        if new_reminder is None:
                            print("已取消修改。")
                            continue

                        updated_task = {
                            "reminder": new_reminder
                        }

                    case "4":
                        new_deadline = format_time(
                            "请输入新的截止时间（输入 q 取消）："
                        )

                        if new_deadline is None:
                            print("已取消修改。")
                            continue

                        updated_task = {
                            "deadline": new_deadline
                        }

                    case "5":
                        break

                    case _:
                        print("输入内容无效，请重新输入")
                        continue
                    
                if update_task(tasks,t_id,updated_task) :
                    save_tasks(tasks,"data/tasks.json")
                    print("修改成功！")
                    break
            else:
                print("任务不存在！请重新输入")
                continue
            

    elif choice == "4":
        name = input("选择你要删除的任务：")
        found = False

        for task_id,task in tasks.items():
            if task["name"] == name:
                found = True
                break
        if found:
            confirm = input("确定要删除这个任务吗？(y/n)：").strip().lower()

            if confirm == "y":
                if delete_task(tasks, task_id):
                    save_tasks(tasks, "data/tasks.json")
                    print("删除成功！")
            elif confirm == "n":
                print("已取消删除。")
            else:
                print("输入无效，已取消删除。")
        else:
            print("任务不存在，请重新输入")


    elif choice == "5":

        while True:
            new_name = get_input("请输入任务名称（输入 q 取消）：")

            if new_name is None:
                print("已取消创建任务。")
                break

            if not new_name:
                print("任务名称不能为空，请重新输入！")
                continue

            duplicate = False
            for task in tasks.values():
                if task["name"] == new_name:
                    duplicate = True
                    break

            if duplicate:
                print("该任务名称已存在，请使用其他名称！")
                continue

            break

        if new_name is None:
            continue

        while True:
            new_cycle = get_input(
                "请选择任务周期(daily/weekly/monthly，输入 q 取消)："
            )

            if new_cycle is None:
                print("已取消创建任务。")
                break

            if new_cycle == "daily":
                new_target = 1
                break
            elif new_cycle in ("weekly", "monthly"):
                new_target = get_positive_integer("请输入目标次数（输入 q 取消）：")

                if new_target is None:
                    break

                break
            else:
                print("周期不存在，请重新输入")
                continue

        if new_cycle is None or new_target is None:
            print("已取消创建任务。")
            continue
        
        new_reminder = format_time("请输入提醒时间（输入 q 取消）：")
        if new_reminder is None:
            print("已取消创建任务。")
            continue

        new_deadline = format_time("请输入每日截止时间（输入 q 取消）：")
        if new_deadline is None:
            print("已取消创建任务。")
            continue

        new_task = {
            "name" : new_name,
            "cycle" : new_cycle,
            "target" : new_target,
            "reminder" : new_reminder,
            "deadline" : new_deadline
        }
        if create_task(tasks,new_task):
            save_tasks(tasks,"data/tasks.json")
        else:
            print("创建错误")


    elif choice == "6":
        break
    else:
        print("无效操作，请重新选择！")
        continue
