import os
import re
from PIL import Image, ImageDraw, ImageFont
from itertools import combinations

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
        try:
            l0 = float(match.group('l0'))
            l1 = float(match.group('l1'))
            t_gen = int(match.group('t_gen'))
            alpha0 = float(match.group('alpha0'))
        except ValueError as ve:
            print(f"解析文件名 '{filename}' 时出错: {ve}")
            continue

        # 更新参数集合
        params['l0'].add(l0)
        params['l1'].add(l1)
        params['t_gen'].add(t_gen)
        params['alpha0'].add(alpha0)

        # 存储图片路径
        key = (l0, l1, t_gen, alpha0)
        data[key] = os.path.join(input_dir, filename)
    else:
        print(f"文件名 '{filename}' 不符合预期模式，跳过。")

# 将参数集合排序
for key in params:
    params[key] = sorted(params[key])

# 获取所有参数的列表
param_names = ['l0', 'l1', 't_gen', 'alpha0']

# 枚举所有固定的两参数组合（即选择2个参数作为固定参数）
fixed_param_combinations = list(combinations(param_names, 2))

# 自定义图片大小
standard_size = (200, 200)  # 宽度 x 高度

# 自定义占位图（用于缺失的图片）
def create_missing_image(size, text="Missing"):
    img = Image.new('RGB', size, color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except IOError:
        font = ImageFont.load_default()
    text_width, text_height = font.getsize(text)
    position = ((size[0] - text_width) // 2, (size[1] - text_height) // 2)
    draw.text(position, text, fill=(255, 0, 0), font=font)
    return img

missing_image = create_missing_image(standard_size)

# 函数：根据固定参数和变量参数获取图片路径
def get_image_path(fixed_params, fixed_values, var_params, var_values):
    key = {}
    for param, value in zip(fixed_params, fixed_values):
        key[param] = value
    for param, value in zip(var_params, var_values):
        key[param] = value
    return data.get((key['l0'], key['l1'], key['t_gen'], key['alpha0']), None)

# 函数：拼接图像网格并添加标签
def create_image_grid(grid_images, var1_values, var2_values, var1_name, var2_name):
    # 定义标签区域的尺寸
    label_padding_x = 100  # 左侧标签区域的宽度
    label_padding_y = 100  # 下方标签区域的高度
    title_padding = 50     # 标题区域的高度
    label_font_size = 20   # 标签字体大小

    # 尝试加载字体
    try:
        font = ImageFont.truetype("arial.ttf", label_font_size)
    except IOError:
        font = ImageFont.load_default()

    # 网格尺寸
    grid_cols = len(var2_values)
    grid_rows = len(var1_values)

    # 总图像尺寸
    total_width = label_padding_x + grid_cols * standard_size[0]
    total_height = title_padding + grid_rows * standard_size[1] + label_padding_y

    # 创建一个白色背景的大图，包括标签区域
    grid_img = Image.new('RGB', (total_width, total_height), color=(255, 255, 255))
    draw = ImageDraw.Draw(grid_img)

    # 绘制变量2的标签（列标签）
    for col, var2 in enumerate(var2_values):
        text = f"{var2}"
        text_width, text_height = font.getsize(text)
        x = label_padding_x + col * standard_size[0] + (standard_size[0] - text_width) // 2
        y = title_padding + grid_rows * standard_size[1] + (label_padding_y - text_height) // 2
        draw.text((x, y), text, fill=(0, 0, 0), font=font)

    # 绘制变量1的标签（行标签）
    for row, var1 in enumerate(var1_values):
        text = f"{var1}"
        text_width, text_height = font.getsize(text)
        x = (label_padding_x - text_width) // 2
        y = title_padding + row * standard_size[1] + (standard_size[1] - text_height) // 2
        draw.text((x, y), text, fill=(0, 0, 0), font=font)

    # 绘制变量名作为标题
    title_font_size = 24
    try:
        title_font = ImageFont.truetype("arial.ttf", title_font_size)
    except IOError:
        title_font = ImageFont.load_default()

    # 绘制变量1名称（左侧顶部）
    title1 = var1_name
    text_width, text_height = title_font.getsize(title1)
    x = (label_padding_x - text_width) // 2
    y = (title_padding - text_height) // 2
    draw.text((x, y), title1, fill=(0, 0, 0), font=title_font)

    # 绘制变量2名称（下方右侧）
    title2 = var2_name
    text_width, text_height = title_font.getsize(title2)
    x = label_padding_x + (grid_cols * standard_size[0] - text_width) // 2
    y = title_padding + grid_rows * standard_size[1] + (label_padding_y - text_height) // 2
    draw.text((x, y), title2, fill=(0, 0, 0), font=title_font)

    # 绘制网格中的图片
    for row, var1 in enumerate(var1_values):
        for col, var2 in enumerate(var2_values):
            img = grid_images.get((var1, var2))
            if img:
                grid_img.paste(img, (label_padding_x + col * standard_size[0], title_padding + row * standard_size[1]))
            else:
                # 如果图片缺失，使用占位图
                grid_img.paste(missing_image, (label_padding_x + col * standard_size[0], title_padding + row * standard_size[1]))

    return grid_img

# 遍历所有固定参数组合
missing_report = []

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
            missing_images = []
            found_images = 0

            for var1 in var_values1:
                for var2 in var_values2:
                    fixed_values = [fixed_val1, fixed_val2]
                    var_values = [var1, var2]
                    img_path = get_image_path(fixed_params, fixed_values, var_params, var_values)
                    if img_path and os.path.exists(img_path):
                        try:
                            img = Image.open(img_path)
                            img = img.resize(standard_size, Image.ANTIALIAS)
                            grid_images[(var1, var2)] = img
                            found_images += 1
                        except Exception as e:
                            print(f"加载图片 '{img_path}' 时出错: {e}")
                            grid_images[(var1, var2)] = None
                            missing_images.append((var1, var2))
                    else:
                        grid_images[(var1, var2)] = None
                        missing_images.append((var1, var2))

            if found_images == 0:
                print(f"固定参数 {fixed_params[0]}={fixed_val1}, {fixed_params[1]}={fixed_val2} 下没有找到任何图片，跳过。")
                continue

            # 创建网格图像
            grid_img = create_image_grid(grid_images, var_values1, var_values2, var_params[0], var_params[1])

            if grid_img:
                # 构建输出文件名，格式为固定参数及其值
                output_filename = f"{fixed_params[0]}={fixed_val1}_{fixed_params[1]}={fixed_val2}.png"
                output_path = os.path.join(output_dir, output_filename)

                # 保存拼接后的图像
                try:
                    grid_img.save(output_path)
                    print(f"已保存组合图像: {output_path}")
                    if missing_images:
                        print(f"警告: {len(missing_images)} 张图片缺失，固定参数 {fixed_params[0]}={fixed_val1}, {fixed_params[1]}={fixed_val2}。")
                        # 记录缺失的图片
                        missing_report.append({
                            'fixed_params': fixed_params,
                            'fixed_values': (fixed_val1, fixed_val2),
                            'missing_combinations': missing_images
                        })
                except Exception as e:
                    print(f"保存图片 '{output_path}' 时出错: {e}")
            else:
                print(f"无法创建网格图像，固定参数 {fixed_params[0]}={fixed_val1}, {fixed_params[1]}={fixed_val2}。")

# 保存缺失图片报告
if missing_report:
    report_path = os.path.join(output_dir, "missing_images_report.txt")
    with open(report_path, 'w') as report_file:
        for entry in missing_report:
            fixed_params = entry['fixed_params']
            fixed_values = entry['fixed_values']
            missing = entry['missing_combinations']
            report_file.write(f"固定参数: {fixed_params[0]}={fixed_values[0]}, {fixed_params[1]}={fixed_values[1]}\n")
            report_file.write("缺失的组合:\n")
            for combo in missing:
                report_file.write(f"  {var_params[0]}={combo[0]}, {var_params[1]}={combo[1]}\n")
            report_file.write("\n")
    print(f"缺失图片报告已保存到 '{report_path}'。")

print("双变量分析和结果展示完成。")
