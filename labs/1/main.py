import os
import pandas as pd

# 修改为你的路径
path = "/home/lyr/Main/Softer/ML/labs/1/datas/yii2"

# 获取路径下所有xlsx文件
xlsx_files = [f for f in os.listdir(path) if f.endswith(".xlsx")]

# 存储每个表的表头
headers = {}

for file in xlsx_files:
    file_path = os.path.join(path, file)
    try:
        # 读取 Excel 第一张表的表头
        df = pd.read_excel(file_path, nrows=0)
        headers[file] = df.columns.tolist()
    except Exception as e:
        headers[file] = f"读取失败: {e}"

# 输出结果
for file, cols in headers.items():
    print(f"文件: {file}")
    print(f"表头: {cols}")
    print("-" * 50)
