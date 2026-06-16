import pandas as pd
import random
from datetime import datetime, timedelta

# ===================== 配置项 =====================
DATA_COUNT = 3000  
RAW_DATA_PATH = "校园赛事原始数据.csv"

# ===================== 生成数据 =====================
def generate_mock_data():
    events = []
    event_types = ["田径100米", "田径800米", "篮球联赛", "足球赛", "羽毛球单打", "乒乓球双打"]
    departments = ["计算机学院", "经济管理学院", "机械工程学院", "外国语学院", "数理学院"]
    start_date = datetime(2022, 1, 1)

    for i in range(DATA_COUNT):
        event_time = start_date + timedelta(days=random.randint(0, 1000))
        events.append({
            "赛事ID": f"EVT{10000+i}",
            "赛事名称": random.choice(event_types),
            "赛事类型": random.choice(["田径", "球类", "综合"]),
            "举办时间": event_time.strftime("%Y-%m-%d"),
            "参赛院系": random.choice(departments),
            "参赛人数": random.randint(15, 120),
            "最好成绩": round(random.uniform(8.0, 120.0), 2),
            "参赛人员姓名": f"学生{random.randint(2020000, 2024000)}",
            "学号": f"202{random.randint(0,4)}{random.randint(10000,99999)}"
        })
    return events

# ===================== 执行并保存 =====================
if __name__ == "__main__":
    data_list = generate_mock_data()
    df = pd.DataFrame(data_list)
    df.to_csv(RAW_DATA_PATH, index=False, encoding="utf-8-sig")
    print(f"✅ 数据生成完成！共 {len(data_list)} 条，已保存至 {RAW_DATA_PATH}")