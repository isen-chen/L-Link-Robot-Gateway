import parser
import gateway
import time


def run_l_link():
    print("==========================================")
    print("🤖 L-Link 具身智能指令网关 [系统已就绪]")
    print("已加载规则: ", list(gateway.RULES.keys()))
    print("输入 'quit' 退出")
    print("==========================================\n")

    while True:
        user_input = input("👤 指挥官指令: ").strip()

        if user_input.lower() == 'quit':
            break
        if not user_input:
            continue

        # --- 步骤 1: 语义解析 (大脑) ---
        print("\n🧠 正在调用端侧模型进行语义解析...")
        start_time = time.time()  # 💡 简历核心：记录开始时间

        raw_instruction = parser.get_instruction(user_input)

        end_time = time.time()  # 💡 简历核心：记录结束时间
        latency = end_time - start_time

        # --- 步骤 2: 安全过滤 (网关) ---
        print(f"⏱️  推理延迟: {latency:.2f}s")
        print("🛡️  网关正在进行三层安全校验...")

        # 将解析出来的 JSON 扔进网关
        result = gateway.validate_and_route(raw_instruction)

        # --- 步骤 3: 最终输出 ---
        print(f"📢 系统反馈: {result}")
        print("-" * 40)


if __name__ == "__main__":
    run_l_link()
