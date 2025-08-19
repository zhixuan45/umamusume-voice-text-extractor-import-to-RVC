# 音频处理脚本使用说明

本项目包含两个 Python 脚本，用于处理和组织音频文件，主要为后续的 RVC (Retrieval-based Voice Conversion) 训练做准备。

## 脚本 1: `rename_and_organize.py`

### 功能
此脚本会读取 `output.txt` 文件中的信息，根据其中的文本内容对源目录下的 `.wav` 音频文件进行重命名，并将它们整理到 `organized_audio` 目录下的相应子目录中。

### 工作流程
1.  脚本读取 `output.txt` 文件。该文件的每一行应包含一个音频文件的相对路径和对应的文本描述，两者用 `|` 分隔。例如：`path/to/audio.wav|这是一段描述文本`。
2.  脚本会遍历项目根目录下的所有 `.wav` 文件。
3.  对于找到的每个 `.wav` 文件，它会检查其相对于项目根目录的路径是否在 `output.txt` 中。
4.  如果找到匹配项，脚本会：
    *   取出对应的文本描述。
    *   清理文本，移除不适合用于文件名的字符，并可能截断以符合文件名长度限制。
    *   将清理后的文本作为前缀，与原文件名组合成新的文件名（例如：`描述文本_原文件名.wav`）。
    *   根据原文件所在的子目录，在 `organized_audio` 目录下创建同名子目录。
    *   将原文件复制一份到新目录下，并重命名为新文件名。
5.  如果未在 `output.txt` 中找到对应文本，则会发出警告，文件不会被重命名，但仍会被复制。

### 使用方法
1.  确保 `output.txt` 文件已存在于项目根目录 (`C:\Users\JuziD\Music\素材\savetannhauser`)，并且格式正确。
2.  将所有需要处理的原始 `.wav` 音频文件放置在项目根目录或其任意子目录下。
3.  运行脚本：
    ```bash
    python rename_and_organize.py
    ```
4.  脚本执行完毕后，处理好的音频文件将位于 `organized_audio` 目录下，按原目录结构分类。

---

## 脚本 2: `move_audio_for_rvc.py`

### 功能
此脚本会将 `organized_audio` 目录（或指定的其他源目录）及其所有子目录下的 `.wav` 文件，全部移动到一个集中的目标目录 `rvc_training_audio` 中。这一步通常在重命名和整理之后进行，目的是将所有需要用于 RVC 训练的音频文件汇集到一个文件夹里。

### 工作流程
1.  脚本会遍历指定的 `source_directory`（默认为 `organized_audio`）及其所有子目录。
2.  查找所有 `.wav` 文件。
3.  将找到的每个 `.wav` 文件移动到 `destination_directory`（默认为 `rvc_training_audio`）。
4.  如果目标目录中已存在同名文件，脚本会跳过该文件以避免覆盖。
5.  移动完成后，脚本会报告总共移动了多少个文件。

### 使用方法
1.  确保已经运行过 `rename_and_organize.py` 并且 `organized_audio` 目录下包含了已整理好的音频文件。
2.  运行脚本：
    ```bash
    python move_audio_for_rvc.py
    ```
3.  脚本执行完毕后，所有 `.wav` 文件都将位于 `rvc_training_audio` 目录下，方便进行下一步的 RVC 训练数据准备。

**注意**: 该脚本默认的源目录和目标目录已在代码中写死。如需修改，请编辑 `move_audio_for_rvc.py` 文件中的 `source_directory` 和 `destination_directory` 变量。