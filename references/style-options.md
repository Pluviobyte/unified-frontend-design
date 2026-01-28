# 15种风格详细实现指南

本文档详细说明每种风格的设计特点和CSS实现方法。

---

## 1. 玻璃态 Glassmorphism

### 设计特点
- 半透明背景
- 背景模糊效果
- 微妙的边框光泽
- 层叠的深度感

### 适用场景
现代科技产品、仪表盘、数据可视化

### CSS实现

```css
:root {
  --glass-bg: rgba(255, 255, 255, 0.1);
  --glass-border: rgba(255, 255, 255, 0.2);
  --blur-amount: 16px;
}

.glass-card {
  background: var(--glass-bg);
  backdrop-filter: blur(var(--blur-amount));
  -webkit-backdrop-filter: blur(var(--blur-amount));
  border: 1px solid var(--glass-border);
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

/* 需要深色背景 */
body {
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
}
```

---

## 2. 日系极简 Japanese Minimal

### 设计特点
- 米色/纸张色背景
- 大量留白
- 低对比度
- 安静的氛围

### 适用场景
阅读工具、笔记应用、专注类产品

### CSS实现

```css
:root {
  --bg-primary: #FAF8F3;
  --bg-card: #FEFDFB;
  --text-primary: #2C2C2C;
  --text-secondary: #6B6B6B;
  --accent: #2F5D4E;
  --border: #E8E4DC;
}

body {
  background: var(--bg-primary);
  color: var(--text-primary);
  font-size: 15px;
  line-height: 1.75;
}

.card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 6px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}
```

---

## 3. 奢华暗黑 Luxury Dark

### 设计特点
- 纯黑/深色背景
- 金色/琥珀色强调
- 精致的细节
- 优雅的过渡

### 适用场景
奢侈品、高端服务、VIP会员

### CSS实现

```css
:root {
  --bg-primary: #0A0A0A;
  --bg-secondary: #1C1917;
  --text-primary: #FAFAF9;
  --accent: #CA8A04;
  --accent-hover: #EAB308;
}

body {
  background: var(--bg-primary);
  color: var(--text-primary);
}

.accent-text {
  color: var(--accent);
}

.luxury-border {
  border: 1px solid rgba(202, 138, 4, 0.3);
}

.gold-glow {
  box-shadow: 0 0 30px rgba(202, 138, 4, 0.2);
}
```

---

## 4. 粗野主义 Brutalism

### 设计特点
- 超大粗体字
- 高对比度黑白
- 原始的边框
- 系统字体

### 适用场景
创意机构、艺术展示、设计工作室

### CSS实现

```css
:root {
  --bg: #FFFFFF;
  --text: #000000;
  --border-width: 3px;
}

body {
  background: var(--bg);
  color: var(--text);
  font-family: 'Arial Black', sans-serif;
}

h1 {
  font-size: clamp(3rem, 10vw, 8rem);
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: -0.05em;
}

.brutal-box {
  border: var(--border-width) solid var(--text);
  box-shadow: 8px 8px 0 var(--text);
}

.brutal-box:hover {
  transform: translate(-4px, -4px);
  box-shadow: 12px 12px 0 var(--text);
}
```

---

## 5. 赛博朋克 Cyberpunk

### 设计特点
- 霓虹渐变色
- 暗色背景
- 扫描线/故障效果
- 科幻氛围

### 适用场景
游戏、科技创新、未来主义产品

### CSS实现

```css
:root {
  --bg: #0D0D0D;
  --neon-pink: #FF00FF;
  --neon-cyan: #00FFFF;
  --neon-yellow: #FFFF00;
}

body {
  background: var(--bg);
  color: #FFFFFF;
}

.neon-text {
  color: var(--neon-cyan);
  text-shadow:
    0 0 10px var(--neon-cyan),
    0 0 20px var(--neon-cyan),
    0 0 40px var(--neon-cyan);
}

.scanlines::after {
  content: '';
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0,0,0,0.1) 2px,
    rgba(0,0,0,0.1) 4px
  );
  pointer-events: none;
}

.glitch {
  animation: glitch 0.3s infinite;
}
```

---

## 6. 柔和粉彩 Soft Pastel

### 设计特点
- 柔和的色调
- 大圆角
- 亲切友好
- 可爱的细节

### 适用场景
女性向产品、儿童应用、健康类

### CSS实现

```css
:root {
  --bg: #FFF5F5;
  --pink: #FFC0CB;
  --lavender: #E6E6FA;
  --mint: #98FB98;
  --peach: #FFDAB9;
  --text: #4A4A4A;
}

body {
  background: var(--bg);
  color: var(--text);
}

.pastel-card {
  background: linear-gradient(135deg, var(--pink), var(--lavender));
  border-radius: 24px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(255, 192, 203, 0.3);
}

.button {
  background: var(--peach);
  border-radius: 999px;
  font-weight: 600;
}
```

---

## 7. 企业简洁 Corporate Clean

### 设计特点
- 蓝灰色系
- 专业可信
- 清晰层级
- 适度间距

### 适用场景
B2B产品、SaaS平台、企业官网

### CSS实现

```css
:root {
  --bg: #F8FAFC;
  --card: #FFFFFF;
  --primary: #0F172A;
  --secondary: #475569;
  --accent: #2563EB;
  --border: #E2E8F0;
}

body {
  background: var(--bg);
  color: var(--primary);
  font-family: 'Inter', sans-serif;
}

.card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.button-primary {
  background: var(--accent);
  color: white;
  border-radius: 6px;
  font-weight: 500;
}
```

---

## 8. 复古怀旧 Retro Vintage

### 设计特点
- 复古色调
- 衬线字体
- 纹理背景
- 怀旧感

### 适用场景
餐厅、手工艺品牌、文化项目

### CSS实现

```css
:root {
  --bg: #F5E6D3;
  --text: #2C1810;
  --accent: #8B4513;
  --cream: #FFFEF0;
}

body {
  background: var(--bg);
  color: var(--text);
  font-family: 'Playfair Display', serif;
  background-image: url('noise-texture.png');
}

h1, h2, h3 {
  font-family: 'Fraunces', serif;
  font-weight: 600;
}

.vintage-frame {
  border: 2px solid var(--accent);
  padding: 2rem;
  position: relative;
}

.vintage-frame::before {
  content: '';
  position: absolute;
  inset: 4px;
  border: 1px solid var(--accent);
}
```

---

## 9. 自然有机 Organic Natural

### 设计特点
- 绿色系
- 有机曲线形状
- 自然纹理
- 可持续感

### 适用场景
环保产品、健康食品、有机品牌

### CSS实现

```css
:root {
  --bg: #F0FDF4;
  --forest: #166534;
  --leaf: #22C55E;
  --earth: #78716C;
  --cream: #FEFCE8;
}

body {
  background: var(--bg);
  color: var(--forest);
}

.organic-shape {
  border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%;
}

.leaf-pattern {
  background-image: url('leaf-pattern.svg');
  background-size: 200px;
  opacity: 0.05;
}

.natural-button {
  background: var(--leaf);
  color: white;
  border-radius: 999px;
}
```

---

## 10. 新拟态 Neumorphism

### 设计特点
- 柔和阴影
- 凸起/凹陷效果
- 单色背景
- 微妙的3D感

### 适用场景
控制面板、音乐播放器、设置界面

### CSS实现

```css
:root {
  --bg: #E0E5EC;
  --shadow-light: #FFFFFF;
  --shadow-dark: #A3B1C6;
}

body {
  background: var(--bg);
}

.neu-raised {
  background: var(--bg);
  border-radius: 16px;
  box-shadow:
    8px 8px 16px var(--shadow-dark),
    -8px -8px 16px var(--shadow-light);
}

.neu-pressed {
  background: var(--bg);
  border-radius: 16px;
  box-shadow:
    inset 4px 4px 8px var(--shadow-dark),
    inset -4px -4px 8px var(--shadow-light);
}

.neu-button:active {
  box-shadow:
    inset 4px 4px 8px var(--shadow-dark),
    inset -4px -4px 8px var(--shadow-light);
}
```

---

## 11-15: 其他风格

详见各风格的独立实现示例：

- **便当格子 Bento Grid**：CSS Grid多尺寸卡片布局
- **编辑排版 Editorial**：杂志风大标题+图文混排
- **渐变网格 Gradient Mesh**：CSS多层渐变背景
- **单色极简 Monochrome**：纯黑白灰+极致留白
- **拟物风格 Skeuomorphism**：真实纹理+3D效果+阴影层次

---

## 风格选择建议

| 项目类型 | 推荐风格 |
|---------|---------|
| 科技Dashboard | 玻璃态、企业简洁 |
| 个人博客 | 日系极简、编辑排版 |
| 电商奢侈品 | 奢华暗黑、单色极简 |
| 游戏应用 | 赛博朋克、拟物风格 |
| 医疗健康 | 柔和粉彩、自然有机 |
| 创意作品集 | 粗野主义、渐变网格 |
| 餐饮品牌 | 复古怀旧、自然有机 |
| SaaS产品 | 企业简洁、便当格子 |
