import json
import os
import pandas as pd

def generate_report():
    # 路径配置
    base_path = r'E:\kaifa\workspace\AI\zuoye\20251230\financial_data_pipeline'
    csv_path = os.path.join(base_path, 'data', 'input', 'allData.csv')
    json_path = os.path.join(base_path, 'data', 'dict', 'finance_terms.json')
    
    print("--- 正在生成标准化系统优化报告 ---")

    # 1. 加载生成的字典
    if not os.path.exists(json_path):
        print("❌ 错误：尚未生成 finance_terms.json，请先运行 build_dict.py")
        return
    with open(json_path, 'r', encoding='utf-8') as f:
        finance_dict = json.load(f)

    # 2. 读取原始全量数据
    df_raw = pd.read_csv(csv_path, header=None, names=['term', 'cat'], encoding='utf-8')
    total_terms = len(df_raw)
    mapped_terms = len(finance_dict)

    # 3. 统计各分类的覆盖情况
    # 统计字典中每个标准标签下有多少个词条
    stats = pd.Series(finance_dict.values()).value_counts()

    # 4. 打印报告 (可作为作业附件)
    print(f"\n[数据统计]")
    print(f"- 原始词库总数 (allData.csv): {total_terms} 条")
    print(f"- 成功标准化词条数: {mapped_terms} 条")
    print(f"- 覆盖率: {(mapped_terms/total_terms)*100:.2f}%")

    print(f"\n[标准化分类分布]")
    for label, count in stats.items():
        print(f"- 分类 [{label}]: {count} 个词条")

    # 5. 举例验证金融逻辑
    sample_checks = ["A Round Financing", "Net IRR", "TTM", "Cryptocurrency"]
    print(f"\n[关键术语识别验证]")
    for word in sample_checks:
        status = finance_dict.get(word, "❌ 未识别")
        print(f"- {word} => {status}")

if __name__ == "__main__":
    generate_report()