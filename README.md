# Class Schedule → Apple Calendar

一个使用 **Python 将课程表 CSV 转换为 Apple Calendar `.ics` 文件** 的小工具。  
生成的 `.ics` 文件可以直接导入 Apple Calendar、Google Calendar、Outlook 等支持 iCalendar 的日历应用。

## 功能
- 从 CSV 课表读取课程信息
- 自动计算整个学期的课程日期
- 为每节课生成日历事件
- 导出标准 `.ics` 日历文件

安装依赖：

```bash
pip install pandas icalendar
```

## CSV格式
```bash
| 字段       |        类型       |     示例    |           说明             |
|-----------|-------------------|------------|----------------------------|
| summary   | string            | 微积分      | 课程名称将显示为日历事件标题 |
| build     | string            | 融合馆      | 教学楼名称 |
| classRoom | string            | 401        | 教室编号 |
| startDate | date (YYYY-MM-DD) | 2026-03-10 | 课程开始日期（学期开始） |
| endDate   | date (YYYY-MM-DD) | 2026-07-01 | 课程结束日期（学期结束） |
| classTime | int (1-7)         | 1          | 上课星期，1=周一，2=周二，...，7=周日 |
| startTime | time (HH:MM)      | 10:30      | 上课开始时间 |
| endTime   | time (HH:MM)      | 12:00      | 下课结束时间 |

将csv文件放入data中 将config文件中内容改为csv文件名 运行main函数，结果将放入save文件夹
```