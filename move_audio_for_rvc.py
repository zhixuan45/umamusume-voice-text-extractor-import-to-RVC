import os
import shutil
import sys

# 设置标准输出的编码为UTF-8，以避免打印时出现编码错误
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

def move_wav_files(source_root_dir, destination_dir):
    # 将 source_root_dir 及其子目录下所有的 .wav 文件移动到 destination_dir。
    # 目标文件夹会被创建（如果不存在）。
    
    # 确保目标目录存在
    os.makedirs(destination_dir, exist_ok=True)
    
    moved_count = 0

    # 遍历源目录及其所有子目录
    for root, dirs, files in os.walk(source_root_dir):
        # 跳过目标目录本身（虽然在这个结构下不太可能遇到）
        if os.path.abspath(root) == os.path.abspath(destination_dir):
            continue
            
        for file in files:
            if file.lower().endswith('.wav'):
                source_file_path = os.path.join(root, file)
                # 为了防止重名，可以考虑在新文件名中加入原目录名前缀
                # subdir_name = os.path.basename(root)
                # new_filename = f"{subdir_name}_{file}"
                # 但通常RVC不需要特定的文件名结构，直接使用原名即可
                destination_file_path = os.path.join(destination_dir, file)
                
                # 如果目标文件已存在，可以选择覆盖或跳过
                if os.path.exists(destination_file_path):
                    # 为避免编码问题，不直接打印文件名
                    print(f"Warning: A file with the same name already exists in the destination. Skipping.")
                    continue
                
                try:
                    shutil.move(source_file_path, destination_file_path)
                    # 为避免编码问题，不直接打印文件名
                    print(f"Moved one file.")
                    moved_count += 1
                except Exception as e:
                    # 为避免编码问题，不直接打印文件名和错误信息
                    print(f"Error moving a file: {type(e).__name__}")

    print(f"\nFinished. Total files moved: {moved_count}")

if __name__ == "__main__":
    # 定义源目录（包含所有子目录的根目录）和目标目录
    # 请根据你的实际路径修改这些变量
    source_directory = r"C:\Users\JuziD\Music\素材\savetannhauser\organized_audio"
    destination_directory = r"C:\Users\JuziD\Music\素材\savetannhauser\rvc_training_audio"
    
    print(f"Moving all .wav files from source to destination...")
    move_wav_files(source_directory, destination_directory)
    print("Move operation completed.")