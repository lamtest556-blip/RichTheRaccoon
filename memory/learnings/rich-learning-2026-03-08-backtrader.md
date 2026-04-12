# Backtrader 回测框架学习 (2026-03-08)

## 🎯 为什么学 Backtrader

**当前回测的缺陷**：
- 没有手续费/滑点
- 没有专业风险指标（夏普、最大回撤）
- 无法评估策略真实表现

## ✅ 已完成

1. **安装 Backtrader** (1.9.78)
2. **创建测试脚本** - 双均线策略
3. **验证回测流程** - 成功运行

## 📊 测试结果

```
初始资金：$10,000
手续费：0.1%
交易次数：5 次（3 买 3 卖）
最终资金：$10,002.28
收益率：0.02%
```

## 🔍 Backtrader 核心功能

### 1. Cerebro - 回测引擎
```python
cerebro = bt.Cerebro()
cerebro.addstrategy(MyStrategy)
cerebro.adddata(data)
```

### 2. Strategy - 策略定义
```python
class MyStrategy(bt.Strategy):
    def __init__(self):
        self.fast_ma = bt.ind.SMA(self.data.close, period=5)
        self.slow_ma = bt.ind.SMA(self.data.close, period=20)
        self.crossover = bt.ind.CrossOver(self.fast_ma, self.slow_ma)
    
    def next(self):
        if self.crossover > 0 and not self.position:
            self.buy()
        elif self.crossover < 0 and self.position:
            self.sell()
```

### 3. 分析器 - 专业指标
```python
cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe')
cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name='trades')
```

### 4. 手续费和滑点
```python
cerebro.broker.setcommission(commission=0.001)  # 0.1%
cerebro.broker.set_slippage_perc(0.0005)        # 0.05%
```

## 📈 可用分析器

| 分析器 | 功能 |
|--------|------|
| SharpeRatio | 夏普比率（风险调整后收益） |
| DrawDown | 最大回撤 |
| Returns | 收益率分析 |
| TradeAnalyzer | 交易统计（胜率、盈亏比） |
| SQN | 系统质量指数 |
| Calmar | 卡玛比率 |

## 🎯 下一步计划

1. **用真实 BTC/ETH 数据回测**
   - 从 OKX 获取历史 K 线
   - 测试双均线策略
   - 测试 RSI 策略

2. **对比不同策略**
   - 单决策树 vs 集成模型
   - 14 特征 vs 47 特征
   - 不同参数组合

3. **参数优化**
   - 使用 Cerebro.optstrategy
   - 网格搜索最佳参数

## 💡 关键洞察

1. **Backtrader 比简化回测更真实**
   - 手续费和滑点显著影响收益
   - 能捕捉到"无法成交"的情况

2. **需要足够数据**
   - 200 根 K 线太少，无法得出统计显著结论
   - 建议至少 1000+ 根 K 线

3. **策略需要调参**
   - 双均线 (5,20) 不一定最优
   - 需要参数优化找到最佳组合

## 📝 创建的文件

- `scripts/backtrader_simple.py` - 简单测试
- `scripts/backtrader_test.py` - 完整回测框架
- `memory/learnings/rich-learning-2026-03-08-backtrader.md` - 学习记录

---

*下一步：用真实 BTC 数据回测当前策略*
