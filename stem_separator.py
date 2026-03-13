import subprocess
import os

def separate_stems(file_path, output_dir="separated_stems"):
    os.makedirs(output_dir, exist_ok=True)
        
    # 调用 demucs 官方推荐的命令行指令
    # -n htdemucs 是目前默认的最高质量模型
    command = [
        "demucs",
        "-n", "htdemucs",
        "-o", output_dir,
        file_path
    ]
    
    # 执行命令并等待完成
    process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    if process.returncode == 0:
        # demucs 默认输出路径结构: output_dir/htdemucs/去掉后缀的文件名/
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        result_dir = os.path.join(output_dir, "htdemucs", base_name)
        
        return {
            "status": "success",
            "stems": {
                "vocals": os.path.join(result_dir, "vocals.wav"),
                "drums": os.path.join(result_dir, "drums.wav"),
                "bass": os.path.join(result_dir, "bass.wav"),
                "other": os.path.join(result_dir, "other.wav"),
            }
        }
    else:
        #return {"status": "error", "message": process.stderr.decode('utf-8')}
        # 兼容 Windows 系统的 GBK 编码报错
        try:
            error_msg = process.stderr.decode('utf-8')
        except UnicodeDecodeError:
            error_msg = process.stderr.decode('gbk', errors='replace')
            
        print(f"【Demucs 真实报错信息】: {error_msg}")
        return {"status": "error", "message": error_msg}