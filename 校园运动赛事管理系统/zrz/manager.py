import pandas as pd

class SportsEventManager:
    def __init__(self, data_path="校园赛事清洗后数据.xlsx"):
        """
        初始化赛事管理系统，加载清洗后的数据
        :param data_path: 清洗后的数据文件路径（默认与clean.py生成的文件一致）
        """
        # 加载清洗后的赛事数据
        self.df = pd.read_excel(data_path)
        # 提取参赛人员基础信息（去重后用于管理）
        self.players = self.df[["学号", "参赛人员姓名", "参赛院系", "赛事名称"]].drop_duplicates().reset_index(drop=True)

    # ===================== 1. 参赛人员管理（增删改查） =====================
    def add_player(self, stu_id, name, dept, event):
        """
        新增参赛人员
        :param stu_id: 学号（唯一标识）
        :param name: 参赛人员姓名
        :param dept: 所属院系
        :param event: 报名赛事名称
        """
        new_player = {
            "学号": stu_id,
            "参赛人员姓名": name,
            "参赛院系": dept,
            "赛事名称": event
        }
        # 追加到人员列表
        self.players = pd.concat([self.players, pd.DataFrame([new_player])], ignore_index=True)
        print(f"✅ 新增参赛人员：{name}（学号：{stu_id}），报名赛事：{event}")

    def delete_player(self, stu_id, event=None):
        """
        删除参赛人员（可指定赛事，默认删除该学生所有赛事报名）
        :param stu_id: 学号
        :param event: 目标赛事名称（可选）
        """
        if event:
            self.players = self.players[~((self.players["学号"] == stu_id) & (self.players["赛事名称"] == event))]
            print(f"✅ 已删除学号：{stu_id} 在赛事 {event} 中的报名记录")
        else:
            self.players = self.players[self.players["学号"] != stu_id]
            print(f"✅ 已删除学号：{stu_id} 的所有参赛记录")

    def query_player(self, keyword, by="姓名"):
        """
        查询参赛人员
        :param keyword: 搜索关键词（姓名/学号/院系）
        :param by: 搜索维度（姓名/学号/院系）
        :return: 匹配的查询结果
        """
        if by == "姓名":
            res = self.players[self.players["参赛人员姓名"].str.contains(keyword, na=False)]
        elif by == "学号":
            res = self.players[self.players["学号"].str.contains(keyword, na=False)]
        elif by == "院系":
            res = self.players[self.players["参赛院系"].str.contains(keyword, na=False)]
        else:
            print("❌ 搜索维度仅支持：姓名/学号/院系")
            return None

        print(f"\n🔍 按【{by}】搜索关键词「{keyword}」的结果：")
        if res.empty:
            print("   无匹配记录")
        else:
            print(res)
        return res

    # ===================== 2. 赛事数据统计 =====================
    def event_statistics(self):
        """
        输出核心赛事统计数据
        :return: 统计结果字典
        """
        stats = {
            "总赛事数": self.df["赛事名称"].nunique(),
            "总参赛人次": self.df["参赛人数"].sum(),
            "参赛院系数": self.df["参赛院系"].nunique(),
            "平均单场参赛人数": round(self.df["参赛人数"].mean(), 2),
            "最热门赛事": self.df["赛事名称"].value_counts().idxmax(),
            "参与度最高院系": self.df.groupby("参赛院系")["参赛人数"].sum().idxmax()
        }

        print("\n📊 校园赛事核心统计数据：")
        for k, v in stats.items():
            print(f"  • {k}：{v}")
        return stats

    # ===================== 3. 智能排名计算（按成绩） =====================
    def calculate_ranking(self, event_name, top_n=10):
        """
        计算指定赛事的成绩排名（数值越小成绩越好，适配田径/球类计时类赛事）
        :param event_name: 目标赛事名称
        :param top_n: 展示前N名
        :return: 排名结果DataFrame
        """
        # 筛选目标赛事数据
        event_data = self.df[self.df["赛事名称"] == event_name].copy()
        if event_data.empty:
            print(f"❌ 未找到赛事：{event_name}")
            return None

        # 按最好成绩升序排名（成绩越小越好）
        event_data["排名"] = event_data["最好成绩"].rank(method="min", ascending=True).astype(int)
        rank_data = event_data.sort_values("最好成绩", ascending=True)[
            ["排名", "参赛人员姓名", "参赛院系", "最好成绩"]
        ].head(top_n).reset_index(drop=True)

        print(f"\n🏆 【{event_name}】TOP {top_n} 成绩排名：")
        print(rank_data)
        return rank_data

# ===================== 测试代码 =====================
if __name__ == "__main__":
    # 初始化赛事管理系统
    manager = SportsEventManager()

    # 1. 测试参赛人员管理
    manager.add_player("202300001", "李四", "计算机学院", "田径100米")
    manager.query_player("李四", by="姓名")
    manager.delete_player("202300001", event="田径100米")

    # 2. 测试赛事数据统计
    manager.event_statistics()

    # 3. 测试排名计算（以田径100米为例）
    manager.calculate_ranking("田径100米", top_n=10)