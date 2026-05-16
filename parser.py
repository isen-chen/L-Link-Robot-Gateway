import ollama
import json


def get_instruction(user_text):
    # 1. 设置系统提示词 (System Prompt)
    # 这是机器人的“出厂设定”，强制要求它只能说 JSON 这种机器语言
    system_prompt = """
    你是一个具身智能指令转换器。你只能输出 JSON 格式。

    支持的协议：
    - 复位：{"action": "home"}
    - 扫描：{"action": "scan", "radius": float}

    禁止输出任何自然语言解释，只能输出 JSON。
    """

    # 2. 调用本地 DeepSeek
    # 注意：确保你的 Ollama 已经开启，且安装了 deepseek-r1
    response = ollama.generate(
        model='deepseek-r1',
        system=system_prompt,
        prompt=user_text
    )

    # 3. 提取与清洗数据
    # DeepSeek-R1 有思考过程 <think>，我们要过滤掉它，只拿最后的 {}
    raw_res = response['response']
    try:
        json_start = raw_res.rfind('{')
        json_end = raw_res.rfind('}') + 1
        return raw_res[json_start:json_end]
    except:
        return '{"action": "error"}'


# --- 运行测试 ---
if __name__ == "__main__":
    print("--- 语义解析测试 ---")
    query = "帮我做一个半径为 40 的扫描任务"
    result = get_instruction(query)
    print(f"用户说: {query}")
    print(f"AI 解析结果: {result}")