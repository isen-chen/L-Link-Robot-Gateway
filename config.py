LLM_MODEL = "deepseek-r1:latest"
LLM_TIMEOUT_SECONDS = 15

# 动作白名单及参数安全限制统一放在配置层，避免 parser/gateway 重复维护
ACTION_RULES = {
    "home": {"params": []},
    "scan": {"params": ["radius"], "limits": {"radius": {"min": 0, "max": 100}}},
    "rotate": {"params": ["angle"], "limits": {"angle": {"min": 0, "max": 360}}},
}
