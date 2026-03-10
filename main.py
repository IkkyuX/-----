from util import input_classes, make_ics, clear_message, cycle
import pandas as pd
import configparser
import os
from icalendar import Calendar, Event


# 配置加载
current_file_path = __file__
current_dir = os.path.dirname(os.path.abspath(current_file_path))
config_path = os.path.join(current_dir, 'config.ini')
print(config_path)

cf = configparser.ConfigParser()
cf.read(config_path)

# 课表路径
class_path = os.path.join(current_dir, cf['DEFAULT']['class_path'])
classes = input_classes(class_path) # 读入课表

# 日历路径
save_file = os.path.join(f"{current_dir}/save/", cf['DEFAULT']['outfile_path'])

# 制作日历
iobject = Calendar()
for i in range(len(classes)):
    print(f"当前读取为第 {i} 行: ")
    now_class = classes.iloc[i]
    event_list = cycle(now_class)

    for j in range(len(event_list)):
        iobject.add_component(event_list[j]) # 添加日历事件至实例

    clear_message(1)

# 将日历保存至文件
with open(save_file, "wb") as f:
    f.write(iobject.to_ical())