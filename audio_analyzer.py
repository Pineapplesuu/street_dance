import librosa
import numpy as np

def analyze_audio(file_path):
    # 使用 librosa 加载音频，sr=None 保持原始采样率
    y, sr = librosa.load(file_path, sr=None)
    
    # 1. 计算 BPM
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    # 兼容不同版本 librosa 返回标量或数组的情况
    bpm = round(float(tempo[0] if isinstance(tempo, (np.ndarray, list)) else tempo), 2)
    
    # 2. 计算调性 (Key)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    chroma_mean = np.mean(chroma, axis=1)
    
    keys = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    key_idx = np.argmax(chroma_mean)
    key = keys[key_idx]
    
    return {
        "bpm": bpm,
        "key": key,
        "tags": [f"BPM:{bpm}", f"Key:{key}"]
    }