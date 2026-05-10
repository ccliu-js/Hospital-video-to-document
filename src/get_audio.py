import sounddevice as sd
import queue
import vosk
import json
import wave
import os

def record_and_recognize(file_url: str, duration=None):
    """
    实时录音 + 语音识别，并保存文本和音频文件

    :param file_url: 输出文件基础路径，例如 "/data/output/recording"  
                     会生成 "/data/output/recording.txt" 和 "/data/output/recording.wav"
    :param duration: 可选录制时长（秒），默认 None 表示手动停止（Ctrl+C）
    """
    # 创建保存目录
    os.makedirs(os.path.dirname(file_url), exist_ok=True)
    
    txt_file = f"{file_url}.txt"
    wav_file = f"{file_url}.wav"

    # Vosk 模型
    model = vosk.Model("resource/model-cn-light")
    q = queue.Queue()

    def callback(indata, frames, time, status):
        q.put(bytes(indata))

    rec = vosk.KaldiRecognizer(model, 16000)

    # 用于保存音频
    wf = wave.open(wav_file, 'wb')
    wf.setnchannels(1)
    wf.setsampwidth(2)  # int16 -> 2 bytes
    wf.setframerate(16000)

    print("开始录音和识别...（按 Ctrl+C 停止）")
    try:
        with open(txt_file, "w", encoding="utf-8") as f:
            with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                                   channels=1, callback=callback):
                import time as tm
                start_time = tm.time()
                while True:
                    data = q.get()
                    wf.writeframes(data)  # 写入音频
                    if rec.AcceptWaveform(data):
                        text = json.loads(rec.Result())['text']
                        if text.strip():
                            f.write(text + "\n")
                            f.flush()
                        print(text)
                    else:
                        partial = json.loads(rec.PartialResult())['partial']
                        print(partial, end='\r')  # 实时显示部分文本

                    # 如果传入了固定录制时长
                    if duration is not None and (tm.time() - start_time) >= duration:
                        break
    except KeyboardInterrupt:
        print("\n录音结束（手动停止）")
    finally:
        wf.close()
        print(f"语音已保存到: {wav_file}")
        print(f"识别文本已保存到: {txt_file}")

    # 返回识别文本内容
    with open(txt_file, "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    record_and_recognize("output/recording", duration=3000)  # 录制30秒