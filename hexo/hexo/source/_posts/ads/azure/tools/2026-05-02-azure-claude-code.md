---
title: '在 Claude Code 里使用 Azure OpenAI Coding Plan'
date: 2026-05-02 22:32:00
tags:
  - Claude Code
  - Azure
  - OpenAI
  - Coding Plan
  - AI编程
categories: AI编程工具配置
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---

Claude Code 是 Anthropic 推出的命令行编程工具，接入 Azure OpenAI 可以获得 GPT-4 的强大能力，同时享受 Azure 企业级安全保障。

今天教大家怎么在 Claude Code 里接入 Azure OpenAI 大模型。

<!-- more -->

---

## 一、为什么要在 Claude Code 里用 Azure OpenAI Coding Plan？

### Claude Code 是什么？

Claude Code 是 Anthropic 官方推出的 AI 编程助手，支持代码生成、修改和项目理解。

### 接入 Azure OpenAI 有什么好处？

| 优势 | 说明 |
|------|------|
| 🤖 GPT-4 加持 | OpenAI 最强模型，代码生成质量高 |
| 🏢 企业级安全 | Azure 安全合规，数据不外泄 |
| 🔧 配置简单 | OpenAI兼容接口，5分钟搞定 |
| 🌏 国内节点 | Azure 中国区，响应速度快 |
| 💰 按量计费 | 用多少付多少，不浪费 |

---

## 二、配置步骤

### Step 1：开通 Azure OpenAI 服务

👉 **专属优惠通道**：[https://ai.azure.com](https://ai.azure.com)

开通 Azure OpenAI 服务后，在 Azure 门户中创建一个 OpenAI 资源，获取你的 API Key 和端点地址。

---

### Step 2：在 Claude Code 中配置 Azure OpenAI

Claude Code 支持通过环境变量配置：

```bash
export ANTHROPIC_BASE_URL="https://<你的资源名>.openai.azure.com/v1"
export ANTHROPIC_API_KEY="你的Azure OpenAI API Key"
```

或者修改配置文件：

```json
{
  "provider": "azure-openai",
  "api_key": "你的Azure OpenAI API Key",
  "base_url": "https://<你的资源名>.openai.azure.com/v1",
  "model": "gpt-4"
}
```

---

### Step 3：测试调用

```
用GPT-4帮我解释这段代码的作用
```

---

## 三、常见问题

### Q：需要付费吗？

**A：需要。**

Azure OpenAI 按量计费，用多少付多少。

👉 **专属优惠通道**：[https://ai.azure.com](https://ai.azure.com)

---

## 四、总结

| 内容 | 说明 |
|------|------|
| 适合人群 | 喜欢 Claude Code 的开发者 |
| 配置难度 | ⭐⭐（简单，5分钟搞定） |
| 主要优势 | GPT-4、企业级安全、按量计费 |
| 专属优惠 | 专属链接开卡更划算 |

---

*免责声明：本文含推广链接，通过链接购买不会增加你的费用，但可能为我带来推荐收益。*

---

**作者：程序员晚枫**

全网同名，专注AI工具测评与Python自动化办公教学。

---


<p align="center" id='进群-banner-AI'>
 <a target="_blank" href='https://www.python4office.cn/wechat-group/'>
 <img src="https://raw.atomgit.com/user-images/assets/5027920/87fc1ca4-1a6c-47b8-b234-3e323a1aa827/aiq.jpg" width="100%"/>
 </a>
</p>

**相关阅读：**

- [学AI编程别瞎忙！3步走，从零基础到能做实战项目](https://www.bilibili.com/cheese/play/ss982042944)
- [7 年前 我写下的梦想，今天一看全都实现了](https://mp.weixin.qq.com/s/rwp02LwBTob4d9XQ03Tr2w)
- [Codex 入门指南，从零基础到实战，看这一篇就够了！](https://mp.weixin.qq.com/s/ilvNENMEiPy2uEYyDflvQA)
- [用上 OpenCode 的5 个免费大模型，省了我 200 刀 ChatGPT 年费](https://mp.weixin.qq.com/s/0eL4-CvFDkqHmDYY0YrrwA)
- [日入 1000 后，我把个人网站开源了：拿走代码，你也能跑](https://mp.weixin.qq.com/s/imuuUYYFopkrRlEABUl1IA)
- [PPT 制作神器！Claude Code 审美直接封神](https://mp.weixin.qq.com/s/obGJ2cSLieX2K7ryOdMFpw)
---

## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
