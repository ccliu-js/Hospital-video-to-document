from src.get_audio import record_and_recognize
from src.anaysis_audio_text import summarize_medical_dialogue
from src.generate_report import generate_medical_pdf

output_url = "output/medical_report.pdf"


if __name__ == "__main__":

    record=record_and_recognize("output/recording", duration=30000)  # 触发音频采集，并保存文本和音频文件

    summary = summarize_medical_dialogue(record)# 对采集到的文本进行分析，生成病例描述

    generate_medical_pdf(summary, output_url)  # 将病例描述生成PDF报告，并保存










    





