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
