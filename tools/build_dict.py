import pandas as pd
import json
import os
import io

def build_finance_dict():
    # 1. 精准路径设置
    # 输入文件在 data/input 下
    input_file = r'E:\kaifa\workspace\AI\zuoye\20251230\financial_data_pipeline\data\input\allData.csv'
    # 输出文件在 data/dict 下
    output_dir = r'E:\kaifa\workspace\AI\zuoye\20251230\financial_data_pipeline\data\dict'
    output_json = os.path.join(output_dir, 'finance_terms.json')

    print(f"--- 启动任务 ---")
    print(f"正在读取源文件: {input_file}")

    # 2. 强力读取逻辑：尝试不同编码并禁用标题行
    df = None
    for enc in ['utf-8-sig', 'utf-8', 'gbk']:
        try:
            # 必须设置 header=None，因为 allData.csv 第一行就是数据
            df = pd.read_csv(input_file, header=None, encoding=enc, sep=',', on_bad_lines='skip')
            if not df.empty:
                print(f"✅ 成功读取 CSV (编码: {enc}), 总行数: {len(df)}")
                break
        except Exception:
            continue

    if df is None or df.empty:
        print("❌ 错误：无法读取文件内容，请确认 E:\kaifa... 下是否有 allData.csv")
        return

    # 3. 指定列名：第一列为术语，第二列为分类
    df.columns = ['term', 'category'] + list(df.columns[2:])

    # 4. 定义匹配规则 (基于你 CSV 里的真实词汇)
    rules = {
    "capital_markets": ["TSE", "TSX", "Stock", "Bond", "A-Share", "Listing"], # 涵盖交易所
    "performance_metrics": ["ROI", "IRR", "TTM", "EPS", "Yield"], # 财务指标
    "digital_assets": ["Cryptocurrency", "Bitcoin", "Blockchain"], # 数字货币
    "financing_stage": ["Round", "Financing", "Seed", "Series"], # 融资阶段
    "corporate_governance": ["Trust", "Charter", "Clause", "Board"] # 治理与协议
    }

    mapping_dict = {}

    # 5. 执行匹配
    for _, row in df.iterrows():
        term = str(row['term']).strip()
        # 过滤无效行
        if not term or term.lower() == 'nan':
            continue
            
        for standard_label, keywords in rules.items():
            # 不区分大小写匹配
            if any(kw.lower() in term.lower() for kw in keywords):
                mapping_dict[term] = standard_label
                break

    # 6. 最终保存与验证
    if not mapping_dict:
        print("⚠ 警告：数据已读取，但没有词条匹配到 rules。请检查 CSV 第一列内容。")
        print("CSV 前三行预览：")
        print(df.head(3))
    else:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_json, 'w', encoding='utf-8') as f:
            json.dump(mapping_dict, f, ensure_ascii=False, indent=2)
        print(f"🎉 成功！字典已生成并保存。")
        print(f"映射条数: {len(mapping_dict)}")
        print(f"输出路径: {output_json}")

if __name__ == "__main__":
    build_finance_dict()