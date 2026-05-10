import time
from pathlib import Path
from gpt4all import GPT4All


_MODEL = None


def summarize_medical_dialogue(
    dialogue_text: str,
    model_dir: str | None = None,
    model_name: str = "qwen2.5-7b-instruct-q3_k_m.gguf",
    device: str = "gpu",
    n_ctx: int = 32768,
    max_tokens: int = 350,
    show_time: bool = False,
) -> str:
    """
    外部调用函数：
    输入：医生与患者的对话文本
    输出：约200字医院病例描述
    """

    global _MODEL

    if not dialogue_text or not dialogue_text.strip():
        return "未提供有效的医生与患者对话内容。"

    if model_dir is None:
        base_dir = Path(__file__).resolve().parent.parent
        model_dir = base_dir / "resource"

    if _MODEL is None:
        _MODEL = GPT4All(
            model_name=model_name,
            model_path=str(model_dir),
            device=device,
            n_ctx=n_ctx,
            allow_download=False,
        )

    stop_sequences = [
        "<|im_end|>",
        "<|endoftext|>",
        "<|endoftext|>Human",
        "<|endoftext|>\nHuman",
        "<|endoftext|> Human",
        "Human:",
        "User:",
        "用户：",
        "问题：",
    ]

    prompt = f"""<|im_start|>system
你是一名专业的门诊医生病历书写助手。
你的任务是根据医生与患者的门诊对话，协助接诊医生整理一段“患者情况记录”。

书写角度：
1. 以接诊医生书写门诊病历的角度记录患者情况。
2. 不要使用“我”“我们”“医生认为”等第一人称表达。
3. 使用客观病历语言，例如“患者诉……”“患者因……就诊”“伴……”“否认……”“建议……”。
4. 重点记录患者本次就诊相关信息，而不是写成聊天总结。

内容要求：
1. 只根据原始对话内容记录，不要编造对话中没有的信息。
2. 重点提取：主诉、现病史、伴随症状、既往史、诱因、检查建议、初步处理建议。
3. 如果对话中没有提到某项信息，不要强行补充。
4. 不要输出标题，不要输出列表，不要输出解释。
5. 输出应简洁完整，建议约200字，最多不超过300字；不要为了凑字数而扩写。
6. 只输出最终病历描述，不要续写对话，不要生成新的问题。
<|im_end|>
<|im_start|>user
请根据下面这段医生与患者的门诊对话，从接诊医生书写记录的角度，整理成一段简洁的患者情况记录，建议约200字，最多不超过300字。

医生与患者对话如下：

{dialogue_text}
<|im_end|>
<|im_start|>assistant
"""

    generated_text = ""

    def stop_callback(token_id, token_text):
        nonlocal generated_text

        generated_text += token_text

        for stop_sequence in stop_sequences:
            if stop_sequence in generated_text:
                return False

        return True

    start = time.time()

    response = _MODEL.generate(
        prompt,
        max_tokens=max_tokens,
        temp=0.2,
        top_p=0.9,
        repeat_penalty=1.15,
        callback=stop_callback,
    )

    end = time.time()

    result = response

    for stop_sequence in stop_sequences:
        if stop_sequence in result:
            result = result.split(stop_sequence)[0]

    result = result.strip()

    if show_time:
        print(f"病例描述生成耗时: {end - start:.2f} 秒")

    return result




if __name__ == "__main__":

    dialogue_text = """
    医生：您好，今天哪里不舒服？
    患者：最近总是咳嗽，有点胸闷，晚上比较明显。
    医生：这种情况多久了？
    患者：大概一周左右。
    """

    summary = summarize_medical_dialogue(dialogue_text)

    print(summary)