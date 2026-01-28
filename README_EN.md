# Unified Frontend Design Skill

A Claude Code skill that combines creative design freedom with systematic design principles. This skill provides intelligent scene detection, anti-autopilot user preference confirmation, and a comprehensive design system database.

## Features

- **Anti-Autopilot Mechanism**: Mandatory user preference confirmation before any design work
- **15 Design Styles**: From Glassmorphism to Brutalism, covering all modern frontend aesthetics
- **Intelligent Scene Detection**: Automatically routes to Creative, Systematic, or Hybrid mode
- **Design System Database**: 97 color palettes, 57 font pairings, 50+ styles, 99 UX rules
- **Production-Ready Code**: WCAG AA compliant, responsive, performance-optimized output

## Installation

```bash
# Clone to your Claude Code skills directory
git clone https://github.com/anthropics/claude-code-skills.git
cd claude-code-skills/unified-frontend-design

# Or add directly via Claude Code
npx skills add unified-frontend-design
```

## Directory Structure

```
unified-frontend-design/
├── SKILL.md                    # Main skill entry point
├── README.md                   # This file
├── scripts/
│   └── design_system.py        # Design system search tool
├── data/
│   ├── colors.csv              # 97 color palettes by industry
│   ├── typography.csv          # 57 font pairings with Google Fonts
│   ├── styles.csv              # 50+ style definitions with CSS
│   └── ux-rules.csv            # 99 UX best practices
└── references/
    ├── creative-mode.md        # Creative mode detailed guide
    ├── systematic-mode.md      # Systematic mode detailed guide
    ├── hybrid-workflow.md      # Hybrid workflow documentation
    └── style-options.md        # 15 styles CSS implementation
```

## Usage

### Triggering the Skill

The skill activates when users request frontend design tasks:

- "Create a landing page for..."
- "Design a dashboard..."
- "Build a portfolio website..."
- "Refactor the UI..."

### Workflow

#### Step 0: User Preference Confirmation (Mandatory)

Before any design work, the skill must ask users about:

1. **Style Preference** - Choose from 15 available styles
2. **Color Preference** - Warm, cool, neutral, or brand-specific
3. **Information Density** - Spacious, balanced, or compact

#### Step 1: Scene Detection

The skill automatically detects the project type:

| Keywords | Mode |
|----------|------|
| new, create, build, landing page, portfolio | Creative Mode |
| refactor, optimize, improve, fix, enterprise | Systematic Mode |
| professional but creative, modern but compliant | Hybrid Mode |

#### Step 2: Execute Design Mode

**Creative Mode**: Focus on unique, memorable designs with bold aesthetic choices.

**Systematic Mode**: Data-driven decisions using the design database for industry-standard results.

**Hybrid Mode**: Creative freedom within systematic constraints.

## Available Styles

| Style | Description | Best For |
|-------|-------------|----------|
| Glassmorphism | Frosted glass effect with blur | Dashboards, modern apps |
| Japanese Minimal | Paper beige, low contrast, zen | Reading apps, portfolios |
| Luxury Dark | Black + gold accents | Premium brands, VIP |
| Brutalism | Bold typography, raw borders | Creative agencies |
| Cyberpunk | Neon gradients, glitch effects | Gaming, tech products |
| Soft Pastel | Gentle colors, rounded shapes | Kids apps, wellness |
| Corporate Clean | Blue-gray, professional | B2B, enterprise |
| Retro Vintage | Sepia tones, serif fonts | Restaurants, crafts |
| Organic Natural | Green palette, organic shapes | Eco brands, wellness |
| Neumorphism | Soft shadows, raised/pressed | Controls, settings |
| Bento Grid | Modular card layouts | Dashboards, portfolios |
| Editorial | Magazine-style typography | Blogs, articles |
| Gradient Mesh | Flowing color gradients | Landing pages |
| Monochrome | Pure black/white/gray | Photography, minimal |
| Skeuomorphism | Realistic textures, 3D | Games, nostalgia apps |

## Design System Search

Use the included Python script to search the design database:

```bash
# Generate complete design system
python3 scripts/design_system.py "SaaS dashboard professional" --design-system

# Search colors only
python3 scripts/design_system.py "fintech banking" --domain color

# Search typography only
python3 scripts/design_system.py "elegant luxury" --domain typography

# Search styles only
python3 scripts/design_system.py "glassmorphism dark" --domain style

# Search UX rules only
python3 scripts/design_system.py "accessibility form" --domain ux
```

### Example Output

```
============================================================
  Design System: SaaS dashboard professional
============================================================

## Color Palettes (3 found)
--------------------------------------------------
### 1. SaaS Dashboard
- Primary: #0F172A
- Secondary: #3B82F6
- CTA: #2563EB
- Background: #F8FAFC
- Text: #1E293B

## Typography Pairings (2 found)
--------------------------------------------------
### 1. Modern Professional
- Heading: Inter
- Body: Inter
- Google Fonts: https://fonts.googleapis.com/...

## Style Recommendations (3 found)
--------------------------------------------------
### 1. Corporate Clean
- Effects: Subtle transitions
- Best For: B2B SaaS enterprise
```

## Pre-Delivery Checklist

Before delivering any design, verify:

### Visual Quality
- [ ] No emojis used as icons (use SVG instead)
- [ ] All icons from consistent icon set (Heroicons/Lucide)
- [ ] Hover states do not cause layout shift
- [ ] Theme colors used via CSS variables

### Interaction
- [ ] All clickable elements have cursor: pointer
- [ ] Hover states provide clear visual feedback
- [ ] Transitions are 150-300ms
- [ ] Focus states visible for keyboard navigation

### Accessibility
- [ ] Color contrast ratio >= 4.5:1
- [ ] All images have alt text
- [ ] Form inputs have associated labels
- [ ] prefers-reduced-motion respected

### Responsive
- [ ] Tested at 375px, 768px, 1024px, 1440px
- [ ] No horizontal scroll on mobile
- [ ] Touch targets >= 44px

## Configuration

### CSS Variables Template

```css
:root {
  /* From design system search */
  --color-primary: #recommended-value;
  --color-secondary: #recommended-value;
  --color-cta: #recommended-value;
  --color-background: #recommended-value;
  --color-text: #recommended-value;

  /* Standard spacing (8px base) */
  --space-xs: 0.25rem;
  --space-sm: 0.5rem;
  --space-md: 1rem;
  --space-lg: 1.5rem;
  --space-xl: 2rem;

  /* Transitions */
  --transition-fast: 150ms ease;
  --transition-normal: 250ms ease;
}
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add new styles to `data/styles.csv`
4. Add new color palettes to `data/colors.csv`
5. Update documentation
6. Submit a pull request

## License

MIT License - See LICENSE file for details.

## Related Resources

- [Claude Code Documentation](https://docs.anthropic.com/claude-code)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [Google Fonts](https://fonts.google.com/)
- [Heroicons](https://heroicons.com/)
- [Lucide Icons](https://lucide.dev/)
