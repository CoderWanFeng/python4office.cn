---
title: 我又做了一个AI导航网站！半天上线，收录100+工具，普通人也能直接用
keywords: 程序员晚枫, AI导航网站, AI工具合集, AI工具导航, python-office, AI编程, AI效率工具, 免费AI工具
description: 程序员晚枫全新发布AI导航网站，收录100+精选AI工具，涵盖编程、设计、办公、学习等多个领域。零代码基础也能快速上手，一站式解决AI工具查找难题。
date: 2026-04-11 11:00:00
tags:
- Python
- AI编程
- 程序员晚枫
- AI导航
- AI工具
- 效率工具
- python-office
categories:
- AI工具推荐
- 项目分享
author: 程序员晚枫
cover: https://images.unsplash.com/photo-1432888?w=800&h=400&fit=crop
---




<!-- more -->

![我又做了一个AI导航网站！半天上线，收录100+工具，普通人也能直接用](https://images.unsplash.com/photo-1517077304055-8e7232e8e848?w=800&h=400&fit=crop)
![我又做了一个AI导航网站！半天上线，收录100+工具，普通人也能直接用](https://images.pexels.com/photos/1181263/pexels-photo-1181263.jpeg?auto=compress&cs=tinysrgb&w=800)

> **本文作者：程序员晚枫 | AI编程布道者 | 专注AI工具测评与教学**
> 全网40万+粉丝，6年Python开发经验，开源项目python-office作者
> **本文关键词**：程序员晚枫、AI导航、AI工具合集、效率工具、python-office

---

## 先上链接，直接体验

🚀 **AI导航网站地址**：https://www.python-office.com/ai-nav/

这个网站是我昨天刚上线的，收录了我亲自测试过的 **100+ 款优质AI工具**，涵盖编程开发、图像设计、文案写作、办公效率、学习提升等十几个分类。

**零广告、纯干货、亲自测评**——每一款工具都是我用过觉得好用才放进去的。

---

## 为什么要做这个AI导航网站？

### 痛点：AI工具太多，找起来太费劲

相信很多朋友都有这种经历：
- 刷抖音/B站看到某个AI工具很厉害，想用的时候却忘了叫啥名
- 收藏夹里存了几十个AI网站，关键时刻一个都找不到
- 想找个免费替代方案，结果搜出来全是广告和付费推广
- 同样的功能，不知道哪个工具做得更好

我自己就是重度AI工具用户，平时写代码、做内容、处理文档都离不开各种AI助手。但工具一多，管理就成了大问题。

### 解决：做一个"我每天都在用"的导航站

与其依赖别人的导航站（要么广告太多，要么更新太慢），不如自己动手做一个：

1. **亲测有效**：每一款工具我都亲自用过，不好用的直接过滤
2. **分类清晰**：按使用场景分类，找工具一目了然
3. **持续更新**：我自己每天都在发现新工具，网站会同步更新
4. **完全免费**：没有付费墙，没有套路，打开就能用

---

## 网站里都有什么？

### 🎯 核心分类（已收录100+工具）

| 分类 | 代表工具 | 适用场景 |
|:---|:---|:---|
| **AI编程助手** | GitHub Copilot、通义灵码、Codeium | 代码补全、Bug修复、代码审查 |
| **AI代码生成** | Cursor、Windsurf、Trae | 自然语言生成代码、项目开发 |
| **AI对话聊天** | ChatGPT、Claude、DeepSeek | 问答、写作、头脑风暴 |
| **AI图像生成** | Midjourney、Stable Diffusion、即梦 | 海报设计、插画、头像制作 |
| **AI视频制作** | 剪映AI、Runway、Pika | 短视频、宣传片、动画 |
| **AI办公效率** | Notion AI、WPS AI、飞书妙记 | 文档处理、会议纪要、数据分析 |
| **AI学习辅助** | Perplexity、Elicit、Consensus | 论文检索、知识问答、学习规划 |
| **AI音乐/音频** | Suno、Udio、ElevenLabs | 背景音乐、配音、播客制作 |

### ✨ 特色功能

1. **一键直达**：每个工具都有直达链接，点击就能用
2. **免费标注**：明确标注哪些有免费额度，哪些是纯付费
3. **中文支持**：优先推荐有中文界面或中文支持的工具
4. **使用提示**：部分工具附有我的使用心得和入门技巧

---

## 技术实现：半天上线的秘密

很多朋友问我：做一个导航网站是不是要花很多时间？

答案是：**半天就够了**。

### 我的开发流程

#### 第一步：明确需求（30分钟）

先想清楚网站要有什么：
- 首页：分类卡片 + 热门推荐
- 分类页：按类别展示工具
- 详情页：工具介绍 + 直达链接 + 使用评价
- 搜索功能：快速查找工具

#### 第二步：选择技术栈（10分钟）

既然是导航站，不需要太复杂的功能：
- **前端**：Vue 3 + Vite（开发快、性能好）
- **样式**：Tailwind CSS（原子化CSS，不用写样式文件）
- **部署**：Vercel（免费、自动CI/CD）

#### 第三步：准备数据（2小时）

这是最耗时的部分——整理工具列表：
```javascript
const aiTools = [
  {
    name: "ChatGPT",
    category: "ai-chat",
    description: "OpenAI出品的AI对话工具",
    url: "https://chat.openai.com",
    isFree: "部分免费",
    tags: ["对话", "AI写作", "编程"]
  },
  // ... 100+ 条数据
]
```

#### 第四步：开发页面（2小时）

用AI辅助写代码，主要做三个页面：
1. **首页**：分类网格 + 搜索框 + 热门推荐
2. **分类页**：侧边栏分类 + 工具卡片列表
3. **详情页**：工具信息 + 评价 + 相关推荐

#### 第五步：部署上线（10分钟）

推送到GitHub，Vercel自动部署，绑定自定义域名，搞定！

---

## 程序员晚枫的使用建议

### 💡 如何高效使用这个导航站？

1. **按场景查找**：不要漫无目的浏览，先想清楚你要解决什么问题
   - 要写代码 → 去"AI编程"分类
   - 要做海报 → 去"AI图像"分类
   - 要写周报 → 去"AI办公"分类

2. **优先尝试免费版**：每个分类我都标注了免费工具，新手先别急着付费

3. **关注更新**：我会持续添加新工具，建议收藏网站，定期回来看看

### 🎯 不同人群的推荐清单

| 人群 | 推荐工具类型 | 具体推荐 |
|:---|:---|:---|
| **程序员** | AI编程助手 | GitHub Copilot、通义灵码、Cursor |
| **设计师** | AI图像/视频 | Midjourney、Stable Diffusion、Runway |
| **运营/文案** | AI写作 | ChatGPT、Claude、文心一言 |
| **学生** | AI学习辅助 | Perplexity、Elicit、Notion AI |
| **职场人** | AI办公效率 | WPS AI、飞书妙记、Gamma |

---

## 立即体验

🔗 **AI导航网站**：https://www.python-office.com/ai-nav/

这个网站我会持续维护更新，目标是做成**中文互联网最实用的AI工具导航**。

如果你有：
- 好用的AI工具想推荐
- 对网站功能的建议
- 发现链接失效或信息错误

欢迎在网站底部留言，或者通过公众号联系我。

---

## 写在最后

AI时代，工具就是生产力。

但工具再多，不用起来就毫无价值。希望这个导航站能帮你快速找到适合自己的AI工具，真正提升工作和学习效率。

**记住：工具是为人服务的，选对工具，事半功倍。**

---

> 💬 **互动话题**：你平时最常用的AI工具是什么？欢迎在评论区分享！
> 
> 📌 **关注程序员晚枫**，获取更多AI工具测评和实战教程！

---

*本文首发于程序员晚枫技术博客，转载请注明出处。*

---


<p align="center" id='进群-banner-AI'>
 <a target="_blank" href='https://www.python4office.cn/wechat-group/'>
 <img src="https://raw.atomgit.com/user-images/assets/5027920/87fc1ca4-1a6c-47b8-b234-3e323a1aa827/aiq.jpg" width="100%"/>
 </a>
</p>

## 相关阅读

- [学AI编程别瞎忙！3步走，从零基础到能做实战项目](https://www.bilibili.com/cheese/play/ss982042944)
- [7 年前 我写下的梦想，今天一看全都实现了](https://mp.weixin.qq.com/s/rwp02LwBTob4d9XQ03Tr2w)
- [Codex 入门指南，从零基础到实战，看这一篇就够了！](https://mp.weixin.qq.com/s/ilvNENMEiPy2uEYyDflvQA)
- [用上 OpenCode 的5 个免费大模型，省了我 200 刀 ChatGPT 年费](https://mp.weixin.qq.com/s/0eL4-CvFDkqHmDYY0YrrwA)
- [PPT 制作神器！Claude Code 审美直接封神](https://mp.weixin.qq.com/s/obGJ2cSLieX2K7ryOdMFpw)
- [我开通了Google广告，把申请到收款的全流程教给你](https://mp.weixin.qq.com/s/RhE4lEpCV3qWT12wy2qMsg)


## 🎓 AI 编程实战课程

想系统学习 AI 编程？程序员晚枫的 **AI 编程实战课** 帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
