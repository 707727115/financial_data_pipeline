import os
import shutil
import tempfile
import camelot
import pandas as pd
import markdown
import io
import gc
import time
from datetime import datetime
import json

def parse_pdf(file_path, output_dir):
    """
    真正解决报错的版本：
    1. 规避中文路径对 OpenCV 的影响
    2. 解决文件占用导致的删除权限错误
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # 建立一个不含特殊字符的临时工作目录
    temp_work_dir = tempfile.mkdtemp(prefix="ai_job_")
    tables_json = []
    
    try:
        # 将 PDF 复制到一个绝对安全的路径（纯英文临时名）
        safe_pdf_path = os.path.join(temp_work_dir, "data.pdf")
        shutil.copy2(file_path, safe_pdf_path)
        
        # 执行解析
        # flavor='lattice' 适合有网格的表，'stream' 适合无网格的
        tables = camelot.read_pdf(safe_pdf_path, pages='all', flavor='lattice')
        
        if len(tables) > 0:
            tables_json = [t.df.to_dict(orient='records') for t in tables]
            
    except Exception as e:
        print(f"❌ PDF 解析核心错误: {e}")
    finally:
        # 释放对象引用，协助垃圾回收释放文件句柄
        if 'tables' in locals():
            del tables
        gc.collect() 
        
        # 给系统一点时间释放句柄
        time.sleep(0.5)
        
        # 强制清理临时目录
        shutil.rmtree(temp_work_dir, ignore_errors=True)

    # 结构化输出
    parsed = {
        "metadata": {
            "source": os.path.basename(file_path),
            "parsed_at": datetime.now().isoformat(),
            "status": "completed" if tables_json else "failed"
        },
        "tables": tables_json
    }
    
    output_path = os.path.join(output_dir, f"{os.path.basename(file_path)}.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(parsed, f, ensure_ascii=False, indent=2)
    
    print(f"✅ PDF 处理完成: {os.path.basename(file_path)}")
    return parsed

def parse_md(file_path, output_dir):
    """
    真正修复 FutureWarning 的版本
    """
    os.makedirs(output_dir, exist_ok=True)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    try:
        html_content = markdown.markdown(content, extensions=['tables'])
        # 使用 StringIO 解决 pandas 废弃函数的报错提示
        tables = pd.read_html(io.StringIO(html_content))
        tables_json = [t.to_dict(orient='records') for t in tables]
    except Exception:
        tables_json = []

    parsed = {
        "metadata": {"source": os.path.basename(file_path), "type": "markdown"},
        "tables": tables_json,
        "text": content
    }
    
    output_path = os.path.join(output_dir, f"{os.path.basename(file_path)}.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(parsed, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Markdown 处理完成: {os.path.basename(file_path)}")
    return parsed