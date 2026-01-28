# Unified Frontend Design Skill

[English](./README_EN.md) | 中文

融合创意设计自由度与系统化设计规范的 Claude Code 技能。提供智能场景检测、防沉迷用户偏好确认、以及完整的设计系统数据库。

## 核心功能

- **防沉迷机制**: 设计前强制确认用户偏好，避免AI自动化带来的千篇一律
- **15种设计风格**: 从玻璃态到粗野主义，覆盖现代前端设计的全部美学方向
- **场景智能检测**: 自动识别项目类型，路由到创意/规范/混合模式
- **设计系统数据库**: 97个配色方案、57个字体配对、50+风格定义、99条UX规则
- **生产级代码输出**: 符合WCAG AA标准、响应式、性能优化

## 安装方式

```bash
# 克隆到 Claude Code skills 目录
git clone https://github.com/anthropics/claude-code-skills.git
cd claude-code-skills/unified-frontend-design

# 或通过 Claude Code 直接添加
npx skills add unified-frontend-design
```

## 目录结构

```
unified-frontend-design/
├── SKILL.md                    # 主入口文件
├── README.md                   # 中文说明（本文件）
├── README_EN.md                # English Documentation
├── scripts/
│   └── design_system.py        # 设计系统搜索工具
├── data/
│   ├── colors.csv              # 97个按行业分类的配色方案
│   ├── typography.csv          # 57个字体配对（含Google Fonts链接）
│   ├── styles.csv              # 50+风格定义（含CSS实现）
│   └── ux-rules.csv            # 99条UX最佳实践
└── references/
    ├── creative-mode.md        # 创意模式详细指南
    ├── systematic-mode.md      # 规范模式详细指南
    ├── hybrid-workflow.md      # 混合模式工作流
    └── style-options.md        # 15种风格CSS实现
```

## 使用方法

### 触发方式

当用户请求前端设计任务时，技能自动激活：

- "创建一个落地页..."
- "设计一个仪表盘..."
- "构建一个作品集网站..."
- "重构这个UI..."

### 工作流程

#### Step 0: 用户偏好确认（强制）

设计开始前，必须询问用户：

1. **风格偏好** - 从15种可用风格中选择
2. **配色偏好** - 暖色调、冷色调、中性色、或品牌色
3. **信息密度** - 呼吸感（大留白）、平衡型、紧凑高效

#### Step 1: 场景检测

技能自动检测项目类型：

| 关键词 | 模式 |
|--------|------|
| 新建、创建、构建、落地页、作品集 | 创意模式 |
| 重构、优化、改进、修复、企业级 | 规范模式 |
| 专业但有创意、现代但合规 | 混合模式 |

#### Step 2: 执行设计模式

**创意模式**: 追求独特、令人难忘的设计，大胆的美学选择。

**规范模式**: 数据驱动的设计决策，使用设计数据库确保行业标准。

**混合模式**: 在规范框架内追求创意突破。

## 可用风格

| 风格 | 描述 | 适用场景 |
|------|------|----------|
| 玻璃态 Glassmorphism | 磨砂玻璃效果，模糊背景 | 仪表盘、现代应用 |
| 日系极简 Japanese Minimal | 米色纸张背景，低对比度，禅意 | 阅读应用、作品集 |
| 奢华暗黑 Luxury Dark | 黑色背景 + 金色强调 | 高端品牌、VIP |
| 粗野主义 Brutalism | 超大字体，原始边框 | 创意机构 |
| 赛博朋克 Cyberpunk | 霓虹渐变，故障效果 | 游戏、科技产品 |
| 柔和粉彩 Soft Pastel | 柔和色调，圆润形状 | 儿童应用、健康类 |
| 企业简洁 Corporate Clean | 蓝灰色系，专业感 | B2B、企业应用 |
| 复古怀旧 Retro Vintage | 复古色调，衬线字体 | 餐厅、手工艺品牌 |
| 自然有机 Organic Natural | 绿色系，有机形状 | 环保品牌、健康食品 |
| 新拟态 Neumorphism | 柔和阴影，凸起/凹陷效果 | 控制面板、设置界面 |
| 便当格子 Bento Grid | 模块化卡片布局 | 仪表盘、作品集 |
| 编辑排版 Editorial | 杂志风格大标题 | 博客、文章 |
| 渐变网格 Gradient Mesh | 流动的渐变色彩 | 落地页 |
| 单色极简 Monochrome | 纯黑白灰 | 摄影、极简设计 |
| 拟物风格 Skeuomorphism | 真实纹理，3D效果 | 游戏、怀旧应用 |

## 设计系统搜索

使用内置Python脚本搜索设计数据库：

```bash
# 生成完整设计系统
python3 scripts/design_system.py "SaaS dashboard professional" --design-system

# 单独搜索配色
python3 scripts/design_system.py "fintech banking" --domain color

# 单独搜索字体
python3 scripts/design_system.py "elegant luxury" --domain typography

# 单独搜索风格
python3 scripts/design_system.py "glassmorphism dark" --domain style

# 单独搜索UX规则
python3 scripts/design_system.py "accessibility form" --domain ux
```

### 输出示例

```
============================================================
  设计系统生成: SaaS dashboard professional
============================================================

## 配色方案推荐 (找到 3 个)
--------------------------------------------------
### 1. SaaS Dashboard
- Primary: #0F172A
- Secondary: #3B82F6
- CTA: #2563EB
- Background: #F8FAFC
- Text: #1E293B

## 字体配对推荐 (找到 2 个)
--------------------------------------------------
### 1. Modern Professional
- Heading: Inter
- Body: Inter
- Google Fonts: https://fonts.googleapis.com/...

## 风格推荐 (找到 3 个)
--------------------------------------------------
### 1. Corporate Clean
- Effects: Subtle transitions
- Best For: B2B SaaS enterprise
```

## 交付前检查清单

交付任何设计前，请验证：

### 视觉质量
- [ ] 未使用表情符号作为图标（使用SVG代替）
- [ ] 所有图标来自一致的图标集（Heroicons/Lucide）
- [ ] Hover状态不会导致布局偏移
- [ ] 使用CSS变量定义主题色

### 交互
- [ ] 所有可点击元素有 cursor: pointer
- [ ] Hover状态提供清晰的视觉反馈
- [ ] 过渡动画 150-300ms
- [ ] 焦点状态对键盘导航可见

### 可访问性
- [ ] 颜色对比度 >= 4.5:1
- [ ] 所有图片有alt文本
- [ ] 表单输入有关联的label
- [ ] 尊重 prefers-reduced-motion

### 响应式
- [ ] 测试 375px, 768px, 1024px, 1440px
- [ ] 移动端无水平滚动
- [ ] 触控目标 >= 44px

## CSS变量模板

```css
:root {
  /* 从设计系统搜索获取 */
  --color-primary: #推荐值;
  --color-secondary: #推荐值;
  --color-cta: #推荐值;
  --color-background: #推荐值;
  --color-text: #推荐值;

  /* 标准间距（8px基准） */
  --space-xs: 0.25rem;
  --space-sm: 0.5rem;
  --space-md: 1rem;
  --space-lg: 1.5rem;
  --space-xl: 2rem;

  /* 过渡 */
  --transition-fast: 150ms ease;
  --transition-normal: 250ms ease;
}
```

## 贡献指南

1. Fork 本仓库
2. 创建功能分支
3. 添加新风格到 `data/styles.csv`
4. 添加新配色到 `data/colors.csv`
5. 更新文档
6. 提交 Pull Request

## 许可证

MIT License - 详见 LICENSE 文件

## 相关资源

- [Claude Code 文档](https://docs.anthropic.com/claude-code)
- [WCAG 2.1 指南](https://www.w3.org/WAI/WCAG21/quickref/)
- [Google Fonts](https://fonts.google.com/)
- [Heroicons](https://heroicons.com/)
- [Lucide Icons](https://lucide.dev/)
