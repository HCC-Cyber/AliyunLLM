# 运行前的准备工作:
# 运行下列命令安装第三方依赖
# pip install numpy soundfile openai pyaudio

import os
import base64
# import soundfile as sf
import numpy as np
from openai import OpenAI
import pyaudio

# 1. 初始化客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),  # 确认已配置环境变量
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# 音频播放设置
CHUNK_SIZE = 1024  # 每次播放的音频块大小
SAMPLE_RATE = 24000  # 采样率
FORMAT = pyaudio.paInt16  # 音频格式

# 初始化PyAudio
p = pyaudio.PyAudio()

try:
    # 打开音频流
    stream = p.open(format=FORMAT,
                    channels=1,  # 单声道
                    rate=SAMPLE_RATE,
                    output=True)

    completion = client.chat.completions.create(
        model="qwen2.5-omni-7b",
        messages=[{"role": "user", "content": "你好，生成一段500字的故事。"}],
        modalities=["text", "audio"],  # 指定输出文本和音频
        audio={"voice": "Ethan", "format": "wav"},
        stream=True,  # 必须设置为 True
        stream_options={"include_usage": True},
    )

    # 处理流式响应并实时播放音频
    print("模型回复：")
    audio_chunks = []
    
    for chunk in completion:
        # 处理文本部分
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)

        # 实时处理音频部分
        if chunk.choices and hasattr(chunk.choices[0].delta, "audio") and chunk.choices[0].delta.audio:
            audio_data = chunk.choices[0].delta.audio.get("data", "")
            if audio_data:
                # 解码当前块的音频数据
                wav_bytes = base64.b64decode(audio_data)
                audio_np = np.frombuffer(wav_bytes, dtype=np.int16)
                
                # 将音频数据转换为bytes并播放
                audio_bytes = audio_np.tobytes()
                
                # 写入音频流并播放
                stream.write(audio_bytes)
                
                # 保存音频块用于后续保存完整文件
                audio_chunks.append(audio_np)

    # 停止并关闭音频流
    stream.stop_stream()
    stream.close()
    p.terminate()

    # 保存完整音频文件
    # if audio_chunks:
    #     full_audio = np.concatenate(audio_chunks)
    #     sf.write("audio_assistant.wav", full_audio, samplerate=SAMPLE_RATE)
    #     print("\n音频文件已保存至：audio_assistant.wav")

except Exception as e:
    # 确保在异常情况下也关闭音频流
    try:
        stream.stop_stream()
        stream.close()
        p.terminate()
    except:
        pass
    print(f"请求失败: {e}")