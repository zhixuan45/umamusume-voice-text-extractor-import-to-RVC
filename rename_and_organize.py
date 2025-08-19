import os
import shutil
import sys

# 设置标准输出的编码为UTF-8，以避免打印时出现编码错误
sys.stdout.reconfigure(encoding='utf-8')

# 定义源目录和目标目录
source_dir = r'C:\Users\JuziD\Music\素材\savetannhauser'
organized_dir = r'C:\Users\JuziD\Music\素材\savetannhauser\organized_audio'

# 读取output.txt文件
output_file_path = os.path.join(source_dir, 'output.txt')
with open(output_file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 创建一个字典来存储文件路径和对应的文本
audio_map = {}
for line in lines:
    line = line.strip()
    if line:
        # output.txt 中的路径使用正斜杠 '/'
        parts = line.split('|', 1)
        if len(parts) == 2:
            file_path, text = parts
            # 字典的 key 使用 output.txt 中的原始格式（正斜杠）
            audio_map[file_path] = text

# 遍历源目录中的所有音频文件
for root, dirs, files in os.walk(source_dir):
    # 跳过目标目录本身
    if root == organized_dir:
        continue
        
    for file in files:
        if file.lower().endswith('.wav'): # 假设音频文件是.wav格式
            # 获取相对于源目录的路径 (使用正斜杠 '/')
            relative_path = os.path.relpath(os.path.join(root, file), source_dir)
            relative_path = relative_path.replace(os.sep, '/') # 确保使用 '/' 作为分隔符
            
            if relative_path in audio_map:
                # 获取对应的文本并清理文件名
                text = audio_map[relative_path]
                # 简单清理文本以用作文件名：移除非法字符，保留空格、下划线、连字符和中文/日文/数字/字母
                import re
                safe_text = re.sub(r'[<>:"/\\|?*\x00-\x1F]', '_', text) # 使用下划线替换非法字符
                safe_text = safe_text.strip()
                # 限制文件名长度以避免系统限制
                max_prefix_length = 200 - len(file) - 1 # 1 for underscore
                if max_prefix_length < 1:
                     # 如果原文件名已经很长，则只使用清理后的文本的前200个字符
                     safe_text = safe_text[:200]
                elif len(safe_text) > max_prefix_length:
                    safe_text = safe_text[:max_prefix_length]
                
                # 构建新的文件名和路径
                if safe_text: # 确保前缀不为空
                    new_filename = f"{safe_text}_{file}"
                else:
                    # 如果清理后文本为空，则使用原文件名
                    new_filename = file
                    
                # 创建子目录结构（如果需要），使用 os.sep
                subdir_name = os.path.basename(os.path.dirname(relative_path))
                target_subdir = os.path.join(organized_dir, subdir_name)
                os.makedirs(target_subdir, exist_ok=True)
                
                new_file_path = os.path.join(target_subdir, new_filename)
                
                # 复制并重命名文件
                source_file_path = os.path.join(root, file)
                shutil.copy2(source_file_path, new_file_path)
                # 打印信息
                print(f"Copied and renamed: {file} -> {new_filename} (in {subdir_name})")
            else:
                print(f"Warning: No text found for {relative_path}, file not renamed.")

print("Audio files have been organized and renamed based on output.txt.")