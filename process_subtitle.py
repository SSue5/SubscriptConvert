import sys
import os
import subprocess

def process_srt(input_file):
    # 获取输入文件的基本名称（不含扩展名）
    base_name = os.path.splitext(input_file)[0]
    
    # 读取 SRT 文件
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 按空行分割内容
    blocks = content.strip().split('\n\n')
    
    # 提取字幕文本
    subtitle_lines = []
    for block in blocks:
        lines = block.split('\n')
        if len(lines) >= 3:  # 确保块至少有序号、时间戳和文本
            # 跳过序号和时间戳，只获取文本内容
            subtitle_text = '\n'.join(lines[2:])
            subtitle_lines.append(subtitle_text)
    
    # 用双换行符连接所有字幕文本
    processed_content = '\n\n'.join(subtitle_lines)
    
    # 保存为文本文件
    txt_output = f"{base_name}_processed.txt"
    with open(txt_output, 'w', encoding='utf-8') as f:
        f.write(processed_content)
    
    # 转换为 docx，使用参数确保保留原始格式
    docx_output = f"{base_name}_script.docx"
    # 在转换之前，给每行开头的破折号添加反斜杠转义
    with open(txt_output, 'r', encoding='utf-8') as f:
        content = f.read()
    escaped_content = content.replace('- ', '\\- ')
    with open(txt_output, 'w', encoding='utf-8') as f:
        f.write(escaped_content)
    
    subprocess.run([
        'pandoc',
        txt_output,
        '-o', docx_output,
        '--wrap=none',  # 不自动换行
        '-f', 'markdown',  # 使用 markdown 格式处理输入
        '-t', 'docx',
        '--standalone'  # 生成独立文档
    ])
    print(f"处理完成！生成的文件：\n{txt_output}\n{docx_output}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("使用方法：python process_subtitle.py <srt文件路径>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    if not os.path.exists(input_file):
        print(f"错误：文件 '{input_file}' 不存在")
        sys.exit(1)
    
    process_srt(input_file)