# 规范模式详细指南 (Systematic Mode)

本指南用于重构/优化现有前端项目，确保符合行业标准和UX最佳实践。

## 核心理念

规范模式的目标是**系统化、可维护、专业**的设计。使用数据驱动的设计决策，而非主观判断。

## 数据库资源

本skill包含以下设计资源：

| 资源 | 数量 | 用途 |
|-----|------|-----|
| colors.csv | 97个 | 按产品类型/行业分类的配色方案 |
| typography.csv | 57个 | 字体配对及Google Fonts链接 |
| styles.csv | 50+ | 风格指南及CSS实现 |
| ux-rules.csv | 99条 | UX最佳实践和检查清单 |

## 工作流程

### Step 1: 分析需求

提取关键信息：
- **产品类型**：SaaS, 电商, Dashboard, 企业官网, 博客等
- **行业**：金融, 医疗, 教育, 科技, 零售等
- **技术栈**：React, Vue, Tailwind, 纯HTML/CSS等
- **已有设计**：是否有现有的设计规范需要遵循

### Step 2: 搜索设计系统

使用脚本搜索推荐：

```bash
# 生成完整设计系统
python3 scripts/design_system.py "SaaS dashboard professional" --design-system

# 单独搜索配色
python3 scripts/design_system.py "fintech banking" --domain color

# 单独搜索字体
python3 scripts/design_system.py "elegant luxury" --domain typography

# 单独搜索UX规则
python3 scripts/design_system.py "accessibility form" --domain ux
```

### Step 3: 应用设计规范

#### 配色设置

```css
:root {
  /* 从搜索结果获取 */
  --color-primary: #推荐的Primary;
  --color-secondary: #推荐的Secondary;
  --color-cta: #推荐的CTA;
  --color-background: #推荐的Background;
  --color-text: #推荐的Text;

  /* 状态色 */
  --color-success: #22C55E;
  --color-warning: #F59E0B;
  --color-error: #EF4444;
}
```

#### 字体设置

```css
/* 从typography.csv获取Google Fonts链接 */
@import url('推荐的Google Fonts URL');

:root {
  --font-heading: '推荐的Heading Font', sans-serif;
  --font-body: '推荐的Body Font', sans-serif;
}
```

#### 间距系统

```css
:root {
  /* 8px基准的间距系统 */
  --space-xs: 0.25rem;   /* 4px */
  --space-sm: 0.5rem;    /* 8px */
  --space-md: 1rem;      /* 16px */
  --space-lg: 1.5rem;    /* 24px */
  --space-xl: 2rem;      /* 32px */
  --space-2xl: 3rem;     /* 48px */
}
```

### Step 4: 应用UX最佳实践

按优先级应用：

#### 1. 可访问性 (CRITICAL)

```css
/* 对比度 4.5:1 */
.text-primary { color: #1a1a1a; }
.text-on-dark { color: #ffffff; }

/* 焦点状态 */
*:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* 动效尊重用户偏好 */
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; }
}
```

#### 2. 触控友好 (CRITICAL)

```css
/* 最小触控区域 44x44px */
.button, .link, .interactive {
  min-height: 44px;
  min-width: 44px;
}

/* 可点击元素的cursor */
.clickable {
  cursor: pointer;
}
```

#### 3. 响应式 (HIGH)

```css
/* 断点系统 */
/* Mobile: 375px */
/* Tablet: 768px */
/* Desktop: 1024px */
/* Large: 1440px */

@media (min-width: 768px) { ... }
@media (min-width: 1024px) { ... }
@media (min-width: 1440px) { ... }
```

#### 4. 动画 (MEDIUM)

```css
/* 微交互 150-300ms */
.transition-fast { transition: all 150ms ease; }
.transition-normal { transition: all 200ms ease; }
.transition-slow { transition: all 300ms ease; }

/* 使用transform/opacity，避免width/height */
.hover-effect:hover {
  transform: translateY(-2px);
  opacity: 0.9;
}
```

## Pre-Delivery 检查清单

### 视觉质量
- [ ] 无emoji作为图标（使用SVG）
- [ ] 图标来自一致的图标集（Heroicons/Lucide）
- [ ] Hover状态不会导致布局偏移
- [ ] 使用主题色变量而非硬编码值

### 交互
- [ ] 所有可点击元素有cursor-pointer
- [ ] Hover状态提供清晰的视觉反馈
- [ ] 过渡动画150-300ms
- [ ] 焦点状态对键盘导航可见

### 亮/暗模式
- [ ] 亮色模式文字对比度足够（4.5:1）
- [ ] 玻璃/透明元素在亮色模式下可见
- [ ] 边框在两种模式下都可见
- [ ] 交付前测试两种模式

### 布局
- [ ] 浮动元素与边缘有适当间距
- [ ] 固定导航栏下无隐藏内容
- [ ] 响应式：375px, 768px, 1024px, 1440px
- [ ] 移动端无水平滚动

### 可访问性
- [ ] 所有图片有alt文本
- [ ] 表单输入有关联的label
- [ ] 颜色不是唯一的信息指示器
- [ ] 尊重prefers-reduced-motion

## 常见问题修复

### 图标问题
```html
<!-- 错误 -->
<span>🎨</span>

<!-- 正确 -->
<svg class="w-6 h-6" viewBox="0 0 24 24">...</svg>
```

### 对比度问题
```css
/* 错误 - 对比度不足 */
.text { color: #94A3B8; }

/* 正确 - 亮色模式 */
.text { color: #475569; }
```

### 边框可见性
```css
/* 错误 - 亮色模式下不可见 */
.card { border: 1px solid rgba(255,255,255,0.1); }

/* 正确 */
.card { border: 1px solid rgba(0,0,0,0.1); }
.dark .card { border: 1px solid rgba(255,255,255,0.1); }
```
