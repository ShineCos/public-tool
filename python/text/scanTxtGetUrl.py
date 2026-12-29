# import re


# def extract_image_urls(input_file, output_file):
#     # 定义匹配图片 URL 的正则表达式
#     url_pattern = re.compile(r'!\[.*?\]\((https?://[^\s]+(?:jpg|jpeg|png|gif|bmp|webp))\)')
    
#     # 打开输入文件并读取内容
#     with open(input_file, 'r', encoding='utf-8') as f:
#         content = f.read()
    
#     # 查找所有匹配的图片 URL
#     image_urls = url_pattern.findall(content)
    
#     # 将结果写入输出文件
#     with open(output_file, 'w', encoding='utf-8') as f:
#         for url in image_urls:
#             f.write(url + '\n')
    
#     print(f"已提取图片 URL，并保存到 {output_file} 文件中。")

# # 用户输入文件路径
# input_file = input("请输入需要解析的 txt 文件路径: ").strip()
# # G:\url.txt

# input_file.split
# # 输出文件路径,这个是在当前目录
# output_file = 'out.txt'

# # 执行提取
import re

def extract_image_urls(input_file, output_file):
    # 定义匹配图片 URL 的正则表达式
    url_pattern = re.compile(r'!\[.*?\]\((https?://[^\s\)]+(?:jpg|jpeg|png|gif|bmp|webp))\)')

    # 打开输入文件并读取内容
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 处理 URL 后夹杂非图片链接的字符，确保不干扰后续匹配
    content = re.sub(r'(\)[^\s]*)(?=\s*!\[img\]\()', r'\1 ) ![img](', content)

    # 查找所有匹配的图片 URL
    image_urls = url_pattern.findall(content)

    # 将结果写入输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        for url in image_urls:
            f.write(url + '\n')

    print(f"已提取图片 URL，并保存到 {output_file} 文件中。")

# 用户输入文件路径
input_file = input("请输入需要解析的 txt 文件路径: ").strip()

# 输出文件路径, 这个是在当前目录
output_file = 'out.txt'

# 执行提取
extract_image_urls(input_file, output_file)

# 输出./out.txt

