import pandas as pd

# 配置路径（和你的爬虫生成的文件完全匹配）
RAW_DATA_PATH = "校园赛事原始数据.csv"
CLEAN_DATA_PATH = "校园赛事清洗后数据.xlsx"

# ===================== 数据清洗核心函数 =====================
def data_cleaning():
    # 1. 读取原始数据
    df = pd.read_csv(RAW_DATA_PATH, encoding="utf-8-sig")
    print(f"原始数据条数：{len(df)}")

    # 2. 去除重复数据（按赛事ID+学号去重，避免同一人同一赛事重复报名）
    df = df.drop_duplicates(subset=["赛事ID", "学号"], keep="first")

    # 3. 处理缺失值（空值填充，保证数据完整性）
    df["参赛院系"] = df["参赛院系"].fillna("未知院系")
    df["最好成绩"] = df["最好成绩"].fillna(df["最好成绩"].mean())
    df["参赛人员姓名"] = df["参赛人员姓名"].fillna("未知姓名")

    # 4. 数据类型标准化（保证后续统计、排名计算正常）
    df["举办时间"] = pd.to_datetime(df["举办时间"])
    df["参赛人数"] = df["参赛人数"].astype(int)
    df["最好成绩"] = df["最好成绩"].astype(float)

    # 5. 字段标准化（统一院系名称，避免别名混乱）
    dept_map = {
        "经管学院": "经济管理学院",
        "机械学院": "机械工程学院",
        "外语学院": "外国语学院",
        "数学学院": "数理学院"
    }
    df["参赛院系"] = df["参赛院系"].replace(dept_map)

    # 6. 保存清洗后的数据（Excel格式，方便查看和后续业务使用）
    df.to_excel(CLEAN_DATA_PATH, index=False, engine="openpyxl")
    print(f"✅ 数据清洗完成！清洗后数据条数：{len(df)}，已保存至 {CLEAN_DATA_PATH}")
    return df

# 执行清洗
if __name__ == "__main__":
    clean_df = data_cleaning()
    # 打印前5行，验证清洗结果
    print("\n📋 清洗后数据预览：")
    print(clean_df.head())