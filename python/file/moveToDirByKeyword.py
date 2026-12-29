import os
import shutil

def move_files_with_keyword(src_dir, keyword):
    # 获取源目录最后一级目录名
    last_dir_name = os.path.basename(src_dir)
    
    # 构建目标根路径 (在原目录上加上关键词)
    parent_dir = os.path.dirname(src_dir)  # 获取源目录的父级目录
    dest_root_dir = os.path.join(parent_dir, keyword)  # 拼接新的目标根目录

    # 如果目标根目录不存在，则创建它
    if not os.path.exists(dest_root_dir):
        os.makedirs(dest_root_dir)
    
    # 遍历源目录下的所有文件
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            if keyword in file:
                # 构建源文件路径
                src_file = os.path.join(root, file)
                
                # 构建目标文件的路径
                # 保留原目录结构，在目标根目录下创建对应子目录
                relative_path = os.path.relpath(root, src_dir)
                dest_dir = os.path.join(dest_root_dir, relative_path)
                
                # 如果目标子目录不存在，则创建它
                if not os.path.exists(dest_dir):
                    os.makedirs(dest_dir)
                
                # 构建目标文件路径
                dest_file = os.path.join(dest_dir, file)
                
                # 移动文件
                shutil.move(src_file, dest_file)
                print(f"Moved: {src_file} -> {dest_file}")

# 从键盘输入源路径和关键词
src_dir = input("输入需要源文件路径：")
keyword = input("输入识别关键词，并作为新上级目录：")

# 调用函数
move_files_with_keyword(src_dir, keyword)

'''
假设源目录为 E:/a/b/c，关键词是 关键词，执行后：

src_dir = E:/a/b/c
keyword = 关键词
目标目录将是：E:/a/b/关键词/c
执行过程：

文件名包含 关键词 的文件会从 E:/a/b/c 移动到 E:/a/b/关键词/c。
再看另一个示例：

假设源目录为 E:/e/f/g，关键词是 视频，执行后：

src_dir = E:/e/f/g
keyword = 视频
目标目录将是：E:/e/f/视频/g
小结：
目标路径自动生成，无需手动配置。
文件会根据关键词筛选，且会保留源目录结构。
'''
