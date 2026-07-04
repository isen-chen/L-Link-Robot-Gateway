import json
import re

import ollama

from config import ACTION_RULES, LLM_MODEL, LLM_TIMEOUT_SECONDS


THINK_BLOCK_RE = re.compile(r"<think\b[^>]*>.*?</think>", re.IGNORECASE | re.DOTALL)
JSON_OBJECT_RE = re.compile(r"\{.*?\}", re.DOTALL)


def _clean_model_output(raw_text):
    text = THINK_BLOCK_RE.sub("", raw_text or "")  # 过滤 DeepSeek <think> 思维链
    text = re.sub(r"```(?:json)?|```", "", text, flags=re.IGNORECASE)  # 过滤代码块废话
    return text.strip()


def _extract_json(raw_text):
    cleaned_text = _clean_model_output(raw_text)
    match = JSON_OBJECT_RE.search(cleaned_text)  # 只提取首个 JSON 对象，丢弃前后解释
    if not match:
        raise ValueError("未匹配到JSON")
    return json.loads(match.group())


def get_instruction(user_text):
    allowed_actions = list(ACTION_RULES.keys())
    system_prompt = (
        f"你是一个具身智能解析器。必须只输出JSON。合法action只能从这里选: {allowed_actions}。"
        "严禁输出解释、Markdown、<think>。格式示例: {\"action\":\"scan\",\"radius\":40}"
    )

    try:
        client = ollama.Client(timeout=LLM_TIMEOUT_SECONDS)  # 给本地模型调用加超时，防止网关卡死
        response = client.generate(
            model=LLM_MODEL,
            system=system_prompt,
            prompt=user_text,
            stream=False,
        )
        return _extract_json(response.get("response", ""))
    except Exception as exc:
        return {"action": "error", "msg": str(exc)}


if __name__ == "__main__":
    print(get_instruction("帮我扫描40米半径"))
