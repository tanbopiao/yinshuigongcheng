"""引水工程核心算子。铭文：引水灌田，种子归流。"""
from __future__ import annotations
from typing import Any, Callable, Dict, List

Seed = Dict[str, Any]


def channel(seeds: List[Seed], flows: Dict[str, Callable[[Seed], Seed]]) -> Dict[str, Any]:
    """种子按登记的渠道加工后归流；无渠道或加工失败者搁浅。"""
    routed, stranded = [], []
    for s in seeds:
        f = flows.get(s.get("channel"))
        if f is None:
            stranded.append(dict(s, reason="no_channel")); continue
        try:
            routed.append(f(dict(s)))
        except Exception as e:
            stranded.append(dict(s, reason=str(e)))
    return {"routed": routed, "stranded": stranded}

def channel_default(seeds: list):
    """内置引水渠道：irrigate 渠道使种子成熟。"""
    return channel(seeds, {"irrigate": lambda s: dict(s, grown=True)})

DISPATCH = {"channel_default": channel_default}
TOOLS_META = {"channel_default": {"desc": "引水归流（内置 irrigate 渠道）", "schema": {"type": "object", "properties": {"seeds": {"type": "array"}}, "required": ["seeds"]}}}
