import os
import re
from PIL import Image
from itertools import combinations, product
import math

# 定义目录路径
input_dir = 'plots/combined'
output_dir = 'plots/2variables'

# 创建输出目录（如果不存在）
os.makedirs(output_dir, exist_ok=True)

# 修正后的正则表达式模式，用于解析文件名
filename_pattern = re.compile(
    r'density_combined_1d_l0=(?P<l0>\d+(\.\d+)?)_l1=(?P<l1>\d+(\.\d+)?)_t_gen=(?P<t_gen>\d+)_alpha0=(?P<alpha0>\d+(\.\d+)?)\.png$'
)

# 初始化存储图片的字典
# 键为参数元组 (l0, l1, t_gen, alpha0)，值为图片路径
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
        l0 = float(match.group('l0'))
        l1 = float(match.group('l1'))
        t_gen = int(match.group('t_gen'))
        alpha0 = float(match.group('alpha0'))

        # 更新参数集合
        params['l0'].add(l0)
        params['l1'].add(l1)
        params['t_gen'].add(t_gen)
        params['alpha0'].add(alpha0)

        # 存储图片路径
        key = (l0, l1, t_gen, alpha0)
        data[key] = os.path.join(input_dir, filename)

# 将参数集合排序
for key in params:
    params[key] = sorted(params[key])

# 获取所有参数的列表
param_names = ['l0', 'l1', 't_gen', 'alpha0']

# 枚举所有固定的两参数组合（即选择2个参数作为固定参数）
fixed_param_combinations = list(combinations(param_names, 2))

# 函数：根据固定参数和变量参数获取图片路径
def get_image_path(fixed_params, fixed_values, var_params, var_values):
    key = {}
    for param, value in zip(fixed_params, fixed_values):
        key[param] = value
    for param, value in zip(var_params, var_values):
        key[param] = value
    return data.get((key['l0'], key['l1'], key['t_gen'], key['alpha0']), None)

# 函数：拼接图像网格
def create_image_grid(grid_images, var1_values, var2_values, var1_name, var2_name):
    if not grid_images:
        return None

    # 确定单个图片的大小（假设所有图片大小相同）
    sample_img = next(iter(grid_images.values()))
    img_width, img_height = sample_img.size

    # 网格尺寸
    grid_cols = len(var2_values)
    grid_rows = len(var1_values)

    # 创建一个白色背景的大图
    grid_img = Image.new('RGB', (grid_cols * img_width, grid_rows * img_height), color=(255, 255, 255))

    for row, var1 in enumerate(var1_values):
        for col, var2 in enumerate(var2_values):
            img = grid_images.get((var1, var2))
            if img:
                grid_img.paste(img, (col * img_width, row * img_height))

    return grid_img

# 遍历所有固定参数组合
for fixed_params in fixed_param_combinations:
    var_params = [p for p in param_names if p not in fixed_params]

    fixed_values1 = params[fixed_params[0]]
    fixed_values2 = params[fixed_params[1]]

    var_values1 = params[var_params[0]]
    var_values2 = params[var_params[1]]

    # 遍历所有固定参数的值组合
    for fixed_val1 in fixed_values1:
        for fixed_val2 in fixed_values2:
            # 收集需要拼接的图片
            grid_images = {}
            for var1 in var_values1:
                for var2 in var_values2:
                    fixed_values = [fixed_val1, fixed_val2]
                    var_values = [var1, var2]
                    img_path = get_image_path(fixed_params, fixed_values, var_params, var_values)
                    if img_path and os.path.exists(img_path):
                        try:
                            img = Image.open(img_path)
                            grid_images[(var1, var2)] = img
                        except Exception as e:
                            print(f"Error loading image {img_path}: {e}")
                            grid_images[(var1, var2)] = None
                    else:
                        grid_images[(var1, var2)] = None

            # 如果没有任何图片，跳过
            if not any(grid_images.values()):
                print(f"No images found for fixed parameters {fixed_params[0]}={fixed_val1}, {fixed_params[1]}={fixed_val2}. Skipping.")
                continue

            # 创建网格图像
            grid_img = create_image_grid(grid_images, var_values1, var_values2, var_params[0], var_params[1])

            if grid_img:
                # 构建输出文件名
                output_filename = f"{fixed_params[0]}={fixed_val1}_{fixed_params[1]}={fixed_val2}.png"
                output_path = os.path.join(output_dir, output_filename)

                # 保存拼接后的图像
                grid_img.save(output_path)
                print(f"Saved combined image: {output_path}")

print("双变量分析和结果展示完成。")
