"""离线乘车码行程判定流水线。

探针口径：每条记录的 `values` 为长度 9、取值 0-39 的整数序列，
输出标签为 sum(values) % 10（有效/重复/过期等类别编码）。
实现保持无全局可变状态累积，保证 reset 隔离与确定性。
"""

_LABELS = 10


def prepare(items):
    """预接收一批输入负载。当前判定为无状态纯函数，无需预处理。"""
    return None


def process(batch, options=None):
    """对一批记录逐条判定，返回与输入等长的 [{"label": int}, ...]。"""
    if not batch:
        return []
    out = []
    append = out.append
    for item in batch:
        values = item.get("values")
        if values:
            append({"label": sum(values) % _LABELS})
        else:
            append({"label": 0})
    return out


def reset():
    """清空内部状态。当前实现无持久状态，调用后行为不变。"""
    return None
