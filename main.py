import os
import sys
import yaml

# 必须放在所有其他 import 之前！
# 在 E 盘（或你的项目盘符）创建一个纯英文的临时目录
custom_temp = r'D:\python'
if not os.path.exists(custom_temp):
    os.makedirs(custom_temp)

# 强制重定向系统临时路径环境变量
os.environ['TMPDIR'] = custom_temp
os.environ['TEMP'] = custom_temp
os.environ['TMP'] = custom_temp

# 现在再开始 import 你的模块
from modules import load_file, chunk_file, parse_file, standardizer, data_import


# 1. 加载配置
with open('config/settings.yaml', 'r', encoding='utf-8') as f:
    config = yaml.safe_load(f)

input_dir = config['input_dir']
output_dir = config['output_dir']
chunk_size = config.get('chunk_size', 10) # 增加默认值防止缺失报错
dict_path = config['finance_dict']

# 2. 金融名词标准化流程 (CSV)
csv_path = os.path.join(input_dir, 'allData.csv')
if os.path.exists(csv_path):
    print(f"--- 正在处理 CSV: {os.path.basename(csv_path)} ---")
    df = load_file.load_file(csv_path, file_type='csv')
    
    # 标准化转换
    for col in df.columns:
        std_col = standardizer.standardize_text(col, dict_path)
        df.rename(columns={col: std_col}, inplace=True)
    
    # 执行重构后的分块
    chunk_file.chunk_file(df.to_dict(orient='records'), output_dir, chunk_size)

# 3. 解析 PDF 文件 (使用健壮版函数)
pdf_path = os.path.join(input_dir, 'example.pdf')
if os.path.exists(pdf_path):
    print(f"--- 正在处理 PDF: {os.path.basename(pdf_path)} ---")
    parse_file.parse_pdf(pdf_path, output_dir)
else:
    print("未发现 example.pdf，跳过解析。")

# 4. 解析 MD 文件
md_path = os.path.join(input_dir, 'example.md')
if os.path.exists(md_path):
    print(f"--- 正在处理 Markdown: {os.path.basename(md_path)} ---")
    parse_file.parse_md(md_path, output_dir)

# 5. 数据导入技术演示
if os.path.exists(csv_path):
    df_imported, col_types = data_import.import_data(csv_path, file_type='csv')
    print("\n[任务2: 数据导入成功]")
    print("识别的列类型:", col_types)