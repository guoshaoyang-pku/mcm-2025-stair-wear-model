import os
import re
from PIL import Image, ImageDraw, ImageFont
from itertools import combinations

# 定义目录路径
input_dir = 'plots/combined'
output_dir = 'plots/2variables'

# 创建输出目录（如果不存在）
os.makedirs(output_dir, exist_ok=True)

# 正则表达式模式，用于解析文件名
filename_pattern = re.compile(
    r'density_combined_1d_l0=(?P<l0>\d+(\.\d+)?)_l1=(?P<l1>\d+(\.\d+)?)_t_gen=(?P<t_gen>\d+)_alpha0=(?P<alpha0>\d+(\.\d+)?)\.png$'
)

# 初始化存储图片的字典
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
        except ValueError:
            print(f"解析文件名 '{filename}' 时出错，跳过。")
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

# 枚举所有固定的两参数组合
fixed_param_combinations = list(combinations(param_names, 2))

# 辅助函数：获取文本尺寸
def get_text_size(draw, text, font):
    try:
        return draw.textsize(text, font=font)
    except AttributeError:
        bbox = font.getbbox(text)
        width = bbox[2] - bbox[0]
        height = bbox[3] - bbox[1]
        return width, height

# 函数：根据参数获取图片路径
def get_image_path(fixed_params, fixed_values, var_params, var_values):
    key = {param: value for param, value in zip(fixed_params, fixed_values)}
    key.update({param: value for param, value in zip(var_params, var_values)})
    return data.get((key['l0'], key['l1'], key['t_gen'], key['alpha0']), None)

# 函数：创建图像网格并添加标签
def create_image_grid(grid_images, var1_values, var2_values, var1_name, var2_name):
    existing_images = [img for img in grid_images.values() if img is not None]
    if not existing_images:
        return None

    sample_img = existing_images[0]
    img_width, img_height = sample_img.size

    # 标签区域尺寸
    label_padding_left = 100
    label_padding_bottom = 100
    label_font_size = 20
    title_font_size = 24

    # 加载字体
    try:
        font = ImageFont.truetype("arial.ttf", label_font_size)
        title_font = ImageFont.truetype("arial.ttf", title_font_size)
    except IOError:
        font = ImageFont.load_default()
        title_font = ImageFont.load_default()

    grid_cols = len(var2_values)
    grid_rows = len(var1_values)

    total_width = label_padding_left + grid_cols * img_width
    total_height = grid_rows * img_height + label_padding_bottom
    grid_img = Image.new('RGB', (total_width, total_height), color=(255, 255, 255))
    draw = ImageDraw.Draw(grid_img)

    # 绘制变量2的标签（列标签）
    for col, var2 in enumerate(var2_values):
        text = f"{var2}"
        text_width, text_height = get_text_size(draw, text, font)
        x = label_padding_left + col * img_width + (img_width - text_width) // 2
        y = grid_rows * img_height + (label_padding_bottom - text_height) // 2
        draw.text((x, y), text, fill=(0, 0, 0), font=font)

    # 绘制变量1的标签（行标签）
    for row, var1 in enumerate(var1_values):
        text = f"{var1}"
        text_width, text_height = get_text_size(draw, text, font)
        x = (label_padding_left - text_width) // 2
        y = row * img_height + (img_height - text_height) // 2
        draw.text((x, y), text, fill=(0, 0, 0), font=font)

    # 绘制变量名作为标题
    title1 = var1_name
    text_width, text_height = get_text_size(draw, title1, title_font)
    x = (label_padding_left - text_width) // 2
    y = 0
    draw.text((x, y), title1, fill=(0, 0, 0), font=title_font)

    title2 = var2_name
    text_width, text_height = get_text_size(draw, title2, title_font)
    x = label_padding_left + (grid_cols * img_width - text_width) // 2
    y = grid_rows * img_height + (label_padding_bottom - text_height) // 2
    draw.text((x, y), title2, fill=(0, 0, 0), font=title_font)

    # 绘制网格中的图片
    for row, var1 in enumerate(var1_values):
        for col, var2 in enumerate(var2_values):
            img = grid_images.get((var1, var2))
            if img:
                grid_img.paste(img, (label_padding_left + col * img_width, row * img_height))
            else:
                # 添加“Missing”标识
                text = "Missing"
                text_width, text_height = get_text_size(draw, text, font)
                pos_x = label_padding_left + col * img_width + (img_width - text_width) // 2
                pos_y = row * img_height + (img_height - text_height) // 2
                draw.text((pos_x, pos_y), text, fill=(255, 0, 0), font=font)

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
            grid_images = {}
            missing_images = []
            found_images = 0

            for var1 in var_values1:
                for var2 in var_values2:
                    img_path = get_image_path(fixed_params, [fixed_val1, fixed_val2], var_params, [var1, var2])
                    if img_path and os.path.exists(img_path):
                        try:
                            img = Image.open(img_path)
                            grid_images[(var1, var2)] = img
                            found_images += 1
                        except Exception:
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
                output_filename = f"{fixed_params[0]}={fixed_val1}_{fixed_params[1]}={fixed_val2}.png"
                output_path = os.path.join(output_dir, output_filename)
                try:
                    grid_img.save(output_path)
                    print(f"已保存组合图像: {output_path}")
                    if missing_images:
                        print(f"警告: {len(missing_images)} 张图片缺失，固定参数 {fixed_params[0]}={fixed_val1}, {fixed_params[1]}={fixed_val2}。")
                        missing_report.append({
                            'fixed_params': fixed_params,
                            'fixed_values': (fixed_val1, fixed_val2),
                            'missing_combinations': missing_images
                        })
                except Exception as e:
                    print(f"保存图片 '{output_path}' 时出错: {e}")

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
