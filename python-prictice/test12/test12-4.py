
from pathlib import Path
from collections import Counter

dir_path = Path(".")
ext_counter = Counter()
file_count = 0

for file in dir_path.rglob("*"):
    if file.is_file():
        file_count += 1
        ext = file.suffix.lower() or "无扩展名"
        ext_counter[ext] += 1

print(f"文件总数：{file_count}")
print("扩展名分布：")
for ext, cnt in ext_counter.items():
    print(f"{ext}: {cnt} 个")
