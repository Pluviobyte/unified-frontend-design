# 混合模式工作流 (Hybrid Mode)

本指南用于需要同时满足创意独特性和行业规范的项目。

## 适用场景

- 新项目但有严格的行业合规要求
- 重构项目但要求视觉惊艳
- 创意项目但需要企业级可用性
- 用户要求"专业但不无聊"

## 核心原则

**在规范框架内追求创意突破**

```
规范模式提供：边界和基础
     ↓
创意模式提供：在边界内的突破
     ↓
检查清单验证：确保不破坏可用性
```

## 工作流程

### Phase 1: 建立规范基础

首先使用规范模式获取设计系统基础：

```bash
python3 scripts/design_system.py "<产品类型> <行业>" --design-system
```

从结果中获取：
- ✅ 行业推荐的配色方案
- ✅ 专业的字体配对
- ✅ 必须遵守的UX规则

### Phase 2: 识别创意空间

确定哪些区域可以进行创意突破：

| 区域 | 规范约束 | 创意空间 |
|-----|---------|---------|
| **配色** | 使用推荐的色值 | 可以大胆运用比例、渐变 |
| **字体** | 使用推荐的配对 | 可以创意运用字号、字重 |
| **布局** | 保持信息层级 | 可以尝试不对称、重叠 |
| **动效** | 150-300ms、尊重reduced-motion | 可以创意设计入场效果 |
| **背景** | 不影响可读性 | 可以添加纹理、渐变、装饰 |
| **交互** | 44px触控、cursor-pointer | 可以创意hover效果 |

### Phase 3: 执行创意突破

在不破坏规范的前提下添加创意元素：

#### 配色创意运用

```css
/* 规范基础 */
--color-primary: #推荐值;
--color-accent: #推荐值;

/* 创意运用 - 渐变 */
.hero-bg {
  background: linear-gradient(
    135deg,
    var(--color-primary) 0%,
    var(--color-accent) 100%
  );
}

/* 创意运用 - 光晕效果 */
.glow {
  box-shadow: 0 0 40px rgba(var(--color-primary-rgb), 0.3);
}
```

#### 布局创意突破

```css
/* 规范基础 - 保持信息层级 */
.content { max-width: 1200px; }

/* 创意突破 - 突破网格的装饰元素 */
.decorative {
  position: absolute;
  left: -10%;
  width: 120%;
}

/* 创意突破 - 不对称布局 */
.hero-grid {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
}
```

#### 动效创意设计

```css
/* 规范基础 - 时长和用户偏好 */
@media (prefers-reduced-motion: no-preference) {
  .animate {
    animation: fadeInUp 300ms ease;
  }
}

/* 创意突破 - 交错入场 */
.item:nth-child(1) { animation-delay: 0ms; }
.item:nth-child(2) { animation-delay: 80ms; }
.item:nth-child(3) { animation-delay: 160ms; }

/* 创意突破 - 独特的hover效果 */
.card:hover {
  transform: translateY(-4px) rotate(1deg);
}
```

### Phase 4: 验证检查

使用Pre-Delivery检查清单验证创意不破坏可用性：

#### 可访问性验证
- [ ] 所有文字对比度 ≥ 4.5:1
- [ ] 装饰元素不遮挡内容
- [ ] 动效尊重prefers-reduced-motion
- [ ] 焦点状态在创意设计中仍然可见

#### 可用性验证
- [ ] 触控目标仍然 ≥ 44px
- [ ] Hover效果不会导致误触
- [ ] 创意布局在移动端仍然可用
- [ ] 信息层级保持清晰

#### 性能验证
- [ ] 装饰动效不阻塞渲染
- [ ] 渐变/模糊不影响滚动性能
- [ ] 背景图片已优化

## 案例示例

### 案例：金融Dashboard但要求现代感

**规范约束**：
- 配色：深蓝+绿色（金融行业标准）
- 信息层级：数据可读性优先
- 可访问性：严格WCAG AA

**创意突破**：
- 玻璃态卡片（在深色背景上）
- 数据变化的微动效
- 渐变图表填充
- 独特的数据可视化

```css
/* 规范 + 创意融合 */
.data-card {
  /* 规范：颜色、间距 */
  background: rgba(15, 23, 42, 0.8);
  padding: var(--space-lg);

  /* 创意：玻璃效果 */
  backdrop-filter: blur(16px);
  border: 1px solid rgba(255,255,255,0.1);
}

.trend-positive {
  /* 规范：颜色语义 */
  color: var(--color-success);

  /* 创意：微动效 */
  animation: pulseGlow 2s ease infinite;
}
```

### 案例：医疗SaaS但要求友好感

**规范约束**：
- 配色：蓝绿色系（医疗信任感）
- 布局：清晰的信息组织
- 可访问性：严格（医疗用户多样性）

**创意突破**：
- 柔和的有机形状
- 温暖的插图风格
- 友好的圆角和阴影
- 舒缓的过渡动画

```css
/* 规范 + 创意融合 */
.card {
  /* 规范：颜色 */
  background: var(--color-background);

  /* 创意：有机形状 */
  border-radius: 24px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.08);
}

.icon {
  /* 规范：可访问性 */
  width: 48px;
  height: 48px;

  /* 创意：柔和背景 */
  background: linear-gradient(135deg, #E0F2FE, #CCFBF1);
  border-radius: 50%;
}
```

## 决策树

```
用户需求分析
    │
    ├─ 行业有严格规范？
    │   ├─ 是 → 规范模式为主，创意为辅
    │   └─ 否 → 创意模式为主，规范验证
    │
    ├─ 用户强调"专业"？
    │   ├─ 是 → 控制创意程度，偏保守
    │   └─ 否 → 可以更大胆
    │
    └─ 目标用户年龄？
        ├─ 年轻 → 更多动效和视觉冲击
        └─ 年长 → 更注重可读性和稳定
```
