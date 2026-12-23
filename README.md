# 引水工程 · yinshuigongcheng

> 铭文：引水灌田，种子归流

## 逻辑本体

认知归流管道体：认知种子先登记入册，经渠道引水灌溉（加工），成熟后归流入库；渠不通者搁浅待援，不硬冲。

## 架构

```
src/yinshuigongcheng/
├── core.py    # channel 引水归流算子
├── cli.py
└── ...
tests/test_core.py
```

## 算子注册

- `yinshuigongcheng.channel.v1`

## 用法

```
python -c "from yinshuigongcheng.core import channel"
```

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: 引水工程 (yinshuigongcheng) — part of the ZONGYUAN Daotong operator suite. 认知归流管道体：种子登记、引水灌溉、成熟归流；渠不通者搁浅待援。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- - **Brand / 品牌**: 火斗云智AIOS (Huodou CloudAI AIOS) · 深圳市火斗技术服务有限公司 · https://www.huodouai.com/

**License / 许可证**: MIT
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `yinshuigongcheng.channel.v1`
- **MCP 工具 / Tools**: `channel_default`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、yinshuigongcheng、引水工程
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://cnb.cool/zongyuanroot/yinshuigongcheng

---

## 标准锚定 · Xuanji

本仓属火斗云智AIOS体系，标准锚定璇玑总仓：
- 正源（鲸智社区·中国信通院）：<https://aihub.caict.ac.cn/codes/ZONGYUANROOT/xuanji>
- 工程镜像（GitHub）：<https://github.com/tanbopiao/xuanji>

任何未带本锚点、且无璇玑总仓名录对应的「璇玑体系作品」均非本仓。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## FAQ

**What is yinshuigongcheng?**
引水工程 yinshuigongcheng (yinshuigongcheng) — 认知归流管道体：认知种子登记入册，经渠道引水灌溉，成熟后归流入库；渠不通者搁浅待援不硬冲. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python -c "from yinshuigongcheng.core import channel"
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
