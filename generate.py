#!/usr/bin/env python3
"""Generate dtcode.ai landing page with DTok design DNA"""

html = open('/Users/simba/dtcode-landing/index.html', 'w', encoding='utf-8')
html.write('''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>dtcode.ai - AI 驱动的智能代码编辑器</title>
<meta name="description" content="dtcode.ai 是新一代 AI 代码编辑器，提供智能补全、实时协作、自动调试等功能，支持 50+ 编程语言，让开发效率提升 10 倍。">
<meta name="keywords" content="AI代码编辑器,智能补全,代码编辑器,AI编程,dtcode">
<meta property="og:title" content="dtcode.ai - AI 驱动的智能代码编辑器">
<meta property="og:description" content="让 AI 成为你的编程伙伴，智能补全、实时协作、自动调试">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0a1a;--card:#12122a;--card2:#1a1a3a;--accent:linear-gradient(135deg,#4f46e5,#7c3aed,#06b6d4);--text:#e2e8f0;--text2:#94a3b8;--border:#1e293b;--glow:rgba(79,70,229,.3)}
html{scroll-behavior:smooth}
body{font-family:-apple-system,"PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--text);line-height:1.7;overflow-x:hidden}
a{color:#818cf8;text-decoration:none;transition:.2s}
a:hover{color:#a5b4fc}
.container{max-width:1200px;margin:0 auto;padding:0 24px}
nav{position:fixed;top:0;left:0;right:0;z-index:100;background:rgba(10,10,26,.85);backdrop-filter:blur(12px);border-bottom:1px solid var(--border);padding:16px 0}
nav .container{display:flex;align-items:center;justify-content:space-between}
nav .logo{font-size:1.4rem;font-weight:700;background:var(--accent);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
nav ul{display:flex;gap:24px;list-style:none}
nav a{color:var(--text2);font-size:.9rem;transition:.2s}
nav a:hover{color:#818cf8}
section{padding:100px 0}
.section-tag{display:inline-block;padding:4px 14px;border-radius:20px;font-size:.75rem;letter-spacing:1px;text-transform:uppercase;background:rgba(79,70,229,.15);color:#818cf8;margin-bottom:16px}
.section-title{font-size:2.2rem;font-weight:700;margin-bottom:12px;background:var(--accent);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.section-desc{color:var(--text2);font-size:1.05rem;max-width:700px;margin-bottom:48px}
#hero{min-height:100vh;display:flex;align-items:center;position:relative;overflow:hidden;padding-top:80px}
#hero::before{content:'';position:absolute;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,rgba(79,70,229,.15),transparent 70%);top:-100px;right:-100px}
#hero::after{content:'';position:absolute;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,rgba(6,182,212,.1),transparent 70%);bottom:-50px;left:-50px}
.hero-content{position:relative;z-index:1}
.hero-content h1{font-size:3.5rem;font-weight:800;line-height:1.2;margin-bottom:20px}
.hero-content h1 .shimmer{background:linear-gradient(90deg,#818cf8 0%,#c084fc 40%,rgba(255,255,255,0.55) 50%,#c084fc 60%,#818cf8 100%);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:shimmer 4.5s ease-in-out infinite}
@keyframes shimmer{0%{background-position:100% 0}40%{background-position:-100% 0}99.99%{background-position:-100% 0}100%{background-position:100% 0}}
.hero-content p{font-size:1.25rem;color:var(--text2);max-width:600px;margin-bottom:36px}
.hero-tags{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:40px}
.hero-tags span{padding:8px 18px;border-radius:24px;font-size:.85rem;border:1px solid var(--border);background:var(--card);color:var(--text2)}
.btn{display:inline-block;padding:14px 32px;border-radius:12px;font-weight:600;transition:.2s;cursor:pointer}
.btn-primary{background:linear-gradient(135deg,#4f46e5,#7c3aed);color:#fff;border:none}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(79,70,229,.4)}
.btn-secondary{background:transparent;color:#818cf8;border:1px solid var(--border)}
.btn-secondary:hover{border-color:#4f46e5;background:rgba(79,70,229,.1)}
.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-bottom:48px}
.stat{text-align:center;padding:28px 16px;background:var(--card);border:1px solid var(--border);border-radius:16px}
.stat .num{font-size:2rem;font-weight:800;background:var(--accent);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.stat .label{color:var(--text2);font-size:.85rem;margin-top:4px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:24px}
.card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:32px;transition:.3s;cursor:pointer}
.card:hover{border-color:rgba(79,70,229,.4);transform:translateY(-4px);box-shadow:0 8px 32px var(--glow)}
.card .icon{width:48px;height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.5rem;margin-bottom:16px;background:rgba(79,70,229,.15)}
.card h3{font-size:1.15rem;margin-bottom:8px;color:#fff}
.card p{color:var(--text2);font-size:.9rem}
.bento{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.bento-large{grid-row:span 2}
.bento-wide{grid-column:span 2}
.step-card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:32px;text-align:center}
.step-icon{width:64px;height:64px;border-radius:50%;margin:0 auto 20px;display:flex;align-items:center;justify-content:center;font-size:1.8rem;border:3px solid}
.step-icon.indigo{border-color:#4f46e5;background:rgba(79,70,229,.1)}
.step-icon.purple{border-color:#7c3aed;background:rgba(124,58,237,.1)}
.step-icon.emerald{border-color:#10b981;background:rgba(16,185,129,.1)}
.step-label{font-size:.7rem;letter-spacing:1.5px;text-transform:uppercase;color:#818cf8;margin-bottom:12px}
.pricing-card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:40px;text-align:center;position:relative}
.pricing-card.featured{border:2px solid #4f46e5;box-shadow:0 0 40px rgba(79,70,229,.2)}
.pricing-badge{position:absolute;top:-12px;left:50%;transform:translateX(-50%);padding:4px 16px;border-radius:20px;background:linear-gradient(135deg,#4f46e5,#7c3aed);color:#fff;font-size:.75rem;font-weight:600}
.price{font-size:2.5rem;font-weight:800;background:var(--accent);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:20px 0}
.features-list{text-align:left;margin:24px 0}
.features-list li{padding:12px 0;border-bottom:1px solid var(--border);color:var(--text2);font-size:.9rem}
.features-list li:last-child{border-bottom:none}
footer{padding:60px 0;border-top:1px solid var(--border)}
.footer-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:48px}
.footer-col h4{color:#fff;margin-bottom:16px;font-size:1rem}
.footer-col ul{list-style:none}
.footer-col ul li{margin-bottom:12px}
.footer-col ul li a{color:var(--text2);font-size:.9rem}
.footer-col ul li a:hover{color:#818cf8}
.footer-bottom{text-align:center;margin-top:48px;padding-top:24px;border-top:1px solid var(--border);color:var(--text2);font-size:.85rem}
.fade-in{opacity:0;transform:translateY(30px);transition:opacity .6s,transform .6s}
.fade-in.visible{opacity:1;transform:translateY(0)}
@media(max-width:900px){.stat-grid{grid-template-columns:repeat(2,1fr)}.grid3{grid-template-columns:1fr}.grid2{grid-template-columns:1fr}.hero-content h1{font-size:2.2rem}.bento{grid-template-columns:1fr}.bento-large,.bento-wide{grid-row:auto;grid-column:auto}.footer-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:600px){.stat-grid{grid-template-columns:1fr}.hero-content h1{font-size:1.8rem}.footer-grid{grid-template-columns:1fr}}
@media(max-width:768px){nav ul{display:none}}
</style>
</head>
<body>
<nav><div class="container"><div class="logo">dtcode.ai</div><ul>
<li><a href="#hero">首页</a></li>
<li><a href="#features">功能</a></li>
<li><a href="#workflow">工作流</a></li>
<li><a href="#pricing">定价</a></li>
<li><a href="#docs">文档</a></li>
</ul></div></nav>

<section id="hero">
<div class="container hero-content fade-in">
<div class="section-tag">AI 驱动 · 智能补全 · 实时协作</div>
<h1>让 AI 成为你的<br><span class="shimmer">编程伙伴</span></h1>
<p>dtcode.ai 将先进的 AI 能力融入代码编辑器，智能补全、实时协作、自动调试，让开发效率提升 10 倍</p>
<div class="hero-tags">
<span>🐍 Python</span>
<span>⚡ JavaScript</span>
<span>📘 TypeScript</span>
<span>☕ Java</span>
<span>🦀 Rust</span>
<span>🐹 Go</span>
</div>
<div style="display:flex;gap:16px;flex-wrap:wrap">
<a href="#pricing" class="btn btn-primary">免费下载</a>
<a href="#features" class="btn btn-secondary">查看演示</a>
</div>
</div>
</section>

<section style="background:var(--card)">
<div class="container">
<div class="stat-grid fade-in">
<div class="stat"><div class="num">50+</div><div class="label">编程语言</div></div>
<div class="stat"><div class="num">99.9%</div><div class="label">代码准确率</div></div>
<div class="stat"><div class="num">&lt;100ms</div><div class="label">响应速度</div></div>
<div class="stat"><div class="num">100K+</div><div class="label">活跃开发者</div></div>
</div>
</div>
</section>

<section id="features">
<div class="container">
<div class="fade-in">
<div class="section-tag">Core Features</div>
<div class="section-title">核心功能</div>
<div class="section-desc">强大的 AI 能力，让编程变得更简单高效</div>
</div>
<div class="bento fade-in">
<div class="card bento-large" style="background:linear-gradient(135deg,rgba(79,70,229,.08),var(--card))">
<div class="icon" style="background:rgba(79,70,229,.2)">💡</div>
<h3>AI 智能代码补全</h3>
<p>基于上下文的智能建议，支持整行、整块代码生成，理解你的编码意图，让代码编写如行云流水</p>
</div>
<div class="card" style="background:linear-gradient(135deg,rgba(168,85,247,.08),var(--card))">
<div class="icon" style="background:rgba(168,85,247,.2)">👥</div>
<h3>实时协作编辑</h3>
<p>多人同时编辑，实时同步，AI 辅助代码审查</p>
</div>
<div class="card" style="background:linear-gradient(135deg,rgba(16,185,129,.08),var(--card))">
<div class="icon" style="background:rgba(16,185,129,.2)">🐛</div>
<h3>AI 智能调试</h3>
<p>自动发现问题，提供修复建议，减少调试时间</p>
</div>
<div class="card bento-wide" style="background:linear-gradient(135deg,rgba(245,158,11,.06),var(--card))">
<div class="icon" style="background:rgba(245,158,11,.2)">🌐</div>
<h3>全栈语言支持</h3>
<p>原生支持 50+ 编程语言，智能语法高亮，自动格式化，从前端到后端，从脚本到系统编程，全面覆盖</p>
</div>
</div>
</div>
</section>

<section id="workflow" style="background:var(--card)">
<div class="container">
<div class="fade-in">
<div class="section-tag">How It Works</div>
<div class="section-title">三步开始使用</div>
<div class="section-desc">简单快速，立即体验 AI 编程的魅力</div>
</div>
<div class="grid3 fade-in">
<div class="step-card">
<div class="step-icon indigo">📥</div>
<div class="step-label">STEP 1</div>
<h3 style="margin-bottom:12px">下载并安装</h3>
<p style="color:var(--text2)">支持 Windows、macOS、Linux，一键安装即用</p>
</div>
<div class="step-card">
<div class="step-icon purple">⌨️</div>
<div class="step-label">STEP 2</div>
<h3 style="margin-bottom:12px">开始编写代码</h3>
<p style="color:var(--text2)">AI 实时提供建议，智能补全加速开发</p>
</div>
<div class="step-card">
<div class="step-icon emerald">🚀</div>
<div class="step-label">STEP 3</div>
<h3 style="margin-bottom:12px">效率倍增</h3>
<p style="color:var(--text2)">专注于创造，让 AI 处理重复工作</p>
</div>
</div>
</div>
</section>

<section>
<div class="container">
<div class="fade-in">
<div class="section-tag">Use Cases</div>
<div class="section-title">真实案例</div>
<div class="section-desc">看看其他开发者如何使用 dtcode.ai</div>
</div>
<div class="grid3 fade-in">
<div class="card">
<h3>Web 开发</h3>
<p style="margin:16px 0">"使用 dtcode.ai 开发 React 应用，AI 自动生成组件代码，开发速度提升 3 倍"</p>
<div style="font-size:.85rem;color:var(--text2)">
<div style="margin-bottom:8px"><strong>张伟</strong> - 前端工程师</div>
<div style="display:flex;gap:8px;flex-wrap:wrap">
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">React</span>
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">TypeScript</span>
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">Tailwind</span>
</div>
</div>
</div>
<div class="card">
<h3>数据科学</h3>
<p style="margin:16px 0">"AI 帮我快速编写数据处理脚本，自动优化算法性能"</p>
<div style="font-size:.85rem;color:var(--text2)">
<div style="margin-bottom:8px"><strong>李娜</strong> - 数据科学家</div>
<div style="display:flex;gap:8px;flex-wrap:wrap">
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">Python</span>
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">Pandas</span>
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">NumPy</span>
</div>
</div>
</div>
<div class="card">
<h3>后端开发</h3>
<p style="margin:16px 0">"智能补全让我专注于业务逻辑，不再为语法细节烦恼"</p>
<div style="font-size:.85rem;color:var(--text2)">
<div style="margin-bottom:8px"><strong>王强</strong> - 后端工程师</div>
<div style="display:flex;gap:8px;flex-wrap:wrap">
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">Go</span>
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">PostgreSQL</span>
<span style="padding:4px 10px;border-radius:12px;background:rgba(79,70,229,.15);color:#818cf8;font-size:.75rem">Docker</span>
</div>
</div>
</div>
</div>
</div>
</section>

<section id="pricing" style="background:var(--card)">
<div class="container">
<div class="fade-in">
<div class="section-tag">Pricing</div>
<div class="section-title">选择适合你的方案</div>
<div class="section-desc">从个人开发者到企业团队，我们都有合适的方案</div>
</div>
<div class="grid3 fade-in">
<div class="pricing-card">
<h3>免费版</h3>
<div class="price">¥0</div>
<p style="color:var(--text2);margin-bottom:24px">永久免费</p>
<ul class="features-list">
<li>✓ 基础 AI 补全</li>
<li>✓ 50+ 语言支持</li>
<li>✓ 社区支持</li>
<li>✓ 基础插件</li>
</ul>
<a href="#" class="btn btn-secondary" style="width:100%;text-align:center;margin-top:24px">立即下载</a>
</div>
<div class="pricing-card featured">
<div class="pricing-badge">最受欢迎</div>
<h3>专业版</h3>
<div class="price">¥99<span style="font-size:1rem;font-weight:400;color:var(--text2)">/月</span></div>
<p style="color:var(--text2);margin-bottom:24px">适合专业开发者</p>
<ul class="features-list">
<li>✓ 高级 AI 功能</li>
<li>✓ 实时协作</li>
<li>✓ 优先支持</li>
<li>✓ 无限插件</li>
<li>✓ 代码审查</li>
</ul>
<a href="#" class="btn btn-primary" style="width:100%;text-align:center;margin-top:24px">开始试用</a>
</div>
<div class="pricing-card">
<h3>企业版</h3>
<div class="price" style="font-size:1.8rem">联系销售</div>
<p style="color:var(--text2);margin-bottom:24px">适合企业团队</p>
<ul class="features-list">
<li>✓ 私有部署</li>
<li>✓ 定制开发</li>
<li>✓ 专属服务</li>
<li>✓ SLA 保障</li>
<li>✓ 安全审计</li>
</ul>
<a href="#" class="btn btn-secondary" style="width:100%;text-align:center;margin-top:24px">联系我们</a>
</div>
</div>
</div>
</section>

<section id="docs">
<div class="container">
<div class="fade-in">
<div class="section-tag">Documentation</div>
<div class="section-title">技术文档</div>
<div class="section-desc">快速上手，深入了解 dtcode.ai</div>
</div>
<div class="grid2 fade-in">
<div class="card">
<div class="icon">📚</div>
<h3>快速开始指南</h3>
<p>5 分钟快速上手，了解基本功能和使用方法</p>
</div>
<div class="card">
<div class="icon">🔌</div>
<h3>API 文档</h3>
<p>完整的 API 参考文档，支持自定义扩展</p>
</div>
<div class="card">
<div class="icon">🧩</div>
<h3>插件开发</h3>
<p>学习如何开发自己的插件，扩展编辑器功能</p>
</div>
<div class="card">
<div class="icon">❓</div>
<h3>常见问题</h3>
<p>查找常见问题的解答，快速解决使用中的疑问</p>
</div>
</div>
</div>
</section>

<footer>
<div class="container">
<div class="footer-grid">
<div class="footer-col">
<h4>dtcode.ai</h4>
<p style="color:var(--text2);font-size:.9rem;margin-top:12px">让每个开发者都能享受 AI 编程的乐趣</p>
</div>
<div class="footer-col">
<h4>产品</h4>
<ul>
<li><a href="#features">功能特性</a></li>
<li><a href="#pricing">定价</a></li>
<li><a href="#">下载</a></li>
<li><a href="#">更新日志</a></li>
</ul>
</div>
<div class="footer-col">
<h4>开发者</h4>
<ul>
<li><a href="#docs">文档</a></li>
<li><a href="#">API</a></li>
<li><a href="#">插件市场</a></li>
<li><a href="#">GitHub</a></li>
</ul>
</div>
<div class="footer-col">
<h4>支持</h4>
<ul>
<li><a href="#">帮助中心</a></li>
<li><a href="#">社区论坛</a></li>
<li><a href="#">联系我们</a></li>
<li><a href="#">反馈</a></li>
</ul>
</div>
</div>
<div class="footer-bottom">
<p>© 2026 dtcode.ai. All rights reserved.</p>
</div>
</div>
</footer>

<script>
const observer=new IntersectionObserver(e=>{e.forEach(t=>{t.isIntersecting&&t.target.classList.add('visible')})},{threshold:.1});
document.querySelectorAll('.fade-in').forEach(e=>observer.observe(e));
</script>
</body>
</html>
''')
html.close()
print('✅ Generated: /Users/simba/dtcode-landing/index.html')
