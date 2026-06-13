import os
import re
from PIL import Image
from itertools import combinations
import numpy as np

# 定义目录路径
input_dir = 'plots/combined'
output_dir = 'plots/2variables'

# 创建输出目录（如果不存在）
os.makedirs(output_dir, exist_ok=True)

# 正则表达式模式，用于解析文件名
filename_pattern = re.compile(
    r'density_combined_1d_l0=(?P<l0>[^_]+)_l1=(?P<l1>[^_]+)_t_gen=(?P<t_gen>[^_]+)_alpha0=(?P<alpha0>[^.]+)\.png'
)

# 初始化存储图片的四维字典
data = {}

# 集合，用于存储所有参数的唯一值
params = {
    'l0': set(),
    'l1': set(),
    't_gen': set(),
    'alpha0': set()
}

# 读取并解析所有图片文件
for filename in os.listdir(input_dir):
    match = filename_pattern.match(filename)
    if match:
        l0 = match.group('l0')
        l1 = match.group('l1')
        t_gen = match.group('t_gen')
        alpha0 = match.group('alpha0')

        # 更新参数集合
        params['l0'].add(l0)
        params['l1'].add(l1)
        params['t_gen'].add(t_gen)
        params['alpha0'].add(alpha0)

        # 创建嵌套字典结构
        data.setdefault(l0, {}).setdefault(l1, {}).setdefault(t_gen, {})[alpha0] = os.path.join(input_dir, filename)

# 将参数集合排序（假设参数可以转换为浮点数或整数）
for key in params:
    try:
        # 尝试转换为浮点数并排序
        params[key] = sorted(params[key], key=lambda x: float(x))
    except ValueError:
        # 如果无法转换为浮点数，按字符串排序
        params[key] = sorted(params[key])

# 获取所有参数的列表
param_names = ['l0', 'l1', 't_gen', 'alpha0']

# 枚举所有固定的两参数组合（即选择2个参数作为固定参数）
fixed_param_combinations = list(combinations(param_names, 2))

# 函数：获取图片路径，如果不存在则返回 None
def get_image_path(d, p1, p2, p3, p4):
    return d.get(p1, {}).get(p2, {}).get(p3, {}).get(p4, None)

# 函数：拼接图像网格
def create_image_grid(grid, grid_size, image_size):
    grid_width, grid_height = grid_size
    img_width, img_height = image_size
    # 创建一个白色背景的大图
    grid_img = Image.new('RGB', (grid_width * img_width, grid_height * img_height), color=(255, 255, 255))
    
    for (x, y), img in grid.items():
        if img:
            grid_img.paste(img, (x * img_width, y * img_height))
    return grid_img

# 遍历所有固定参数组合
for fixed_params in fixed_param_combinations:
    var_params = [p for p in param_names if p not in fixed_params]
    fixed_param1, fixed_param2 = fixed_params
    var_param1, var_param2 = var_params

    # 获取所有固定参数的值
    fixed_values1 = params[fixed_param1]
    fixed_values2 = params[fixed_param2]

    # 获取所有变化参数的值
    var_values1 = params[var_param1]
    var_values2 = params[var_param2]

    # 遍历所有固定参数的组合
    for val1 in fixed_values1:
        for val2 in fixed_values2:
            # 收集需要拼接的图片
            grid = {}
            for i, v1 in enumerate(var_values1):
                for j, v2 in enumerate(var_values2):
                    img_path = get_image_path(data, val1, val2, v1, v2)
                    if img_path and os.path.exists(img_path):
                        try:
                            img = Image.open(img_path)
                            grid[(i, j)] = img
                        except Exception as e:
                            print(f"Error loading image {img_path}: {e}")
                            grid[(i, j)] = None
                    else:
                        grid[(i, j)] = None

            # 确定单个图片的大小（假设所有图片大小相同）
            sample_img = next((img for img in grid.values() if img is not None), None)
            if sample_img:
                image_size = sample_img.size
            else:
                # 如果所有图片都不存在，跳过
                print(f"No images found for fixed parameters {fixed_param1}={val1}, {fixed_param2}={val2}. Skipping.")
                continue

            # 创建网格图像
            grid_size = (len(var_values1), len(var_values2))
            grid_img = create_image_grid(grid, grid_size, image_size)

            # 构建输出文件名
            output_filename = f"{fixed_param1}={val1}_{fixed_param2}={val2}.png"
            output_path = os.path.join(output_dir, output_filename)

            # 保存拼接后的图像
            grid_img.save(output_path)
            print(f"Saved combined image: {output_path}")

print("双变量分析和结果展示完成。")
