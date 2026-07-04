from config import ACTION_RULES


RULES = ACTION_RULES  # 兼容 main.py 中已有的 gateway.RULES 调用


def _is_number(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)  # 防止字符串/布尔值参与限幅比较导致崩溃


def validate_and_route(instruction):
    if not isinstance(instruction, dict):
        return "🚫 拦截：指令格式错误，必须是JSON对象"  # 防止 parser 异常结果或非 dict 输入击穿网关

    action = instruction.get("action")
    if action not in ACTION_RULES:
        return f"🚫 拦截：非法动作 [{action}]"  # 动作必须命中 config.py 白名单

    rule = ACTION_RULES[action]
    limits = rule.get("limits", {})

    for p_name in rule.get("params", []):
        val = instruction.get(p_name)

        if val is None:
            return f"🚫 拦截：缺失必要参数 [{p_name}]"
        if not _is_number(val):
            return f"🚫 拦截：参数 [{p_name}] 类型错误，必须是数字"  # isinstance(val, (int, float)) 安全检查

        p_limit = limits.get(p_name, {})
        min_val = p_limit.get("min")
        max_val = p_limit.get("max")

        if min_val is not None and val < min_val:
            instruction[p_name] = min_val
            print(f"⚠️ 自动限幅：{p_name} 低于安全值，已重置为 {min_val}")  # 参数下限保护
        if max_val is not None and val > max_val:
            instruction[p_name] = max_val
            print(f"⚠️ 自动限幅：{p_name} 超过安全值，已重置为 {max_val}")  # 参数上限保护

    return f"✅ 准许执行：{instruction}"
