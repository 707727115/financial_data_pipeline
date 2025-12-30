import os
import json
from datetime import datetime

def chunk_file(data, output_dir, chunk_size):
    """
    重构版：支持自定义切块大小，增强JSON Metadata记录
    """
    os.makedirs(output_dir, exist_ok=True)
    
    total_records = len(data)
    # 计算总块数
    total_chunks = (total_records + chunk_size - 1) // chunk_size
    
    for i in range(0, total_records, chunk_size):
        chunk_data = data[i:i + chunk_size]
        chunk_index = (i // chunk_size) + 1
        
        result = {
            "metadata": {
                "chunk_index": chunk_index,
                "total_chunks": total_chunks,
                "chunk_size": len(chunk_data),
                "total_records": total_records,
                "created_time": datetime.now().isoformat()
            },
            "data": chunk_data
        }
        
        file_name = f"chunk_{chunk_index}.json"
        with open(os.path.join(output_dir, file_name), 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(f"成功切分为 {total_chunks} 个文件。")