# dtcode.ai - AI 驱动的智能代码编辑器

> 让 AI 成为你的编程伙伴

## 项目简介

dtcode.ai 是新一代 AI 代码编辑器的官方网站，采用 DTok.ai 的设计 DNA，展示产品的核心功能和价值。

## 设计特点

- **深色主题**：`#0a0a1a` 背景，科技感十足
- **紫蓝青渐变**：`#4f46e5` → `#7c3aed` → `#06b6d4`
- **玻璃态卡片**：半透明背景 + 毛玻璃效果
- **Shimmer 动画**：Hero 标题的光划效果
- **响应式设计**：完美适配移动端、平板、桌面
- **无障碍优化**：焦点态、键盘导航、语义化标签

## 技术栈

- 纯 HTML/CSS/JS（单页面）
- 无需构建工具
- 轻量级交互（Intersection Observer + 移动端导航）
- 易于部署

## 本地预览

直接在浏览器中打开 `index.html` 即可预览：

```bash
open index.html
```

或使用本地服务器：

```bash
python3 -m http.server 8000
# 访问 http://localhost:8000
```

## 项目结构

```
dtcode-landing/
├── index.html       # 主页面（单一源码）
└── README.md        # 项目文档
```

## 部署

### GitHub Pages

1. 推送到 GitHub
2. 在仓库设置中启用 GitHub Pages
3. 选择 `main` 分支作为源

### Vercel / Netlify

直接导入 GitHub 仓库即可自动部署。

## 页面结构

1. **Hero 区域** - 核心卖点 + Shimmer 动画
2. **数据亮点** - 4 个关键指标
3. **核心功能** - Bento Grid 布局 + SVG 图标
4. **工作流程** - 3 步使用指南
5. **真实案例** - 用户故事
6. **定价方案** - 免费版/专业版/企业版
7. **技术文档** - 文档入口
8. **Footer** - 导航链接

## 设计系统

完全沿用 DTok.ai 的设计 DNA：

- 色彩系统：深色主题 + 紫蓝青渐变
- 排版系统：PingFang SC 字体栈
- 组件样式：玻璃态卡片、渐变文字
- 动画效果：淡入上移、悬停变换（支持 prefers-reduced-motion）
- 布局模式：1200px 容器、响应式网格

## 无障碍特性

- ✅ 键盘导航支持
- ✅ 焦点态可见（`:focus-visible`）
- ✅ Skip link（跳转到主内容）
- ✅ 语义化 HTML（`<main>`, `<nav>`, `<section>`）
- ✅ 最小触达面积 44x44px
- ✅ 动画降级（`prefers-reduced-motion`）
- ✅ ARIA 属性支持

## 移动端优化

- ✅ 汉堡菜单导航
- ✅ 响应式布局（375px, 768px, 1024px, 1440px）
- ✅ 触摸友好的交互元素
- ✅ 移动端性能优化

## License

© 2026 dtcode.ai. All rights reserved.
