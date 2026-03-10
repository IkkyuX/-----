import pandas as pd
from icalendar import Calendar, Event
from datetime import datetime, date, timedelta

# 清屏
def clear_message(lines):
    for i in range(lines):
        print("\n")

# 读入课表
def input_classes(path):
    classes = pd.read_csv(path)
    clear_message(10)
    print(f"成功读入课表:\n{classes}")
    clear_message(1)
    return classes

# 制作一条日历事件
def make_ics(summary, description, nowDay, class_start_time, class_end_time):

    # 创建事件
    e = Event()

    # 课程标题
    e.add('summary', summary)
    # print(f"课程标题: {summary}")

    # 课程描述
    e.add('description', description)
    # print(f"课程描述: {description}")

    # print(f"{nowDay} {class_start_time}")
    # 课程时间
    e.add('dtstart', datetime.strptime(f"{nowDay} {class_start_time}", "%Y-%m-%d %H:%M"))
    e.add('dtend', datetime.strptime(f"{nowDay} {class_end_time}", "%Y-%m-%d %H:%M"))

    return e

def cycle(now_class):

    # 基础变量
    summary = now_class['summary']
    description = f"位置: {now_class['build']} {now_class['classRoom']}"
    start_day = datetime.strptime(now_class['startDate'], "%Y-%m-%d") # 开始日期
    end_day = datetime.strptime(now_class['endDate'], "%Y-%m-%d") # 结束日期
    class_start_time = now_class['startTime'] # 开始时间
    class_end_time = now_class['endTime'] # 结束时间

    event_list = []

    delta_days = end_day - start_day # 循环次数
    work_day = now_class['classTime'] # 星期几上课
    # print(f"当前读取课程为：{summary}, 开始距结束共 {delta_days.days} 天")

    # 判断是否是上课的日子
    for i in range(delta_days.days):
        now_day = start_day + timedelta(days=i)
        # print(f"当前查找日期为: {now_day.strftime("%Y-%m-%d")} 星期{now_day.weekday()} 目标{work_day}")
        if work_day - 1 == now_day.weekday():
            event_list.append(make_ics(summary, description, now_day.strftime("%Y-%m-%d"), class_start_time, class_end_time)) # 构建事件
            # print("添加事件至列表")

    # 判断是否返回事件列表
    if event_list:
        print(f"当前课程查找结束 \n课程名: {summary} 共 {len(event_list)} 节")
        return event_list
    else:
        return False
