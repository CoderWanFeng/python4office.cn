---
title: DeepSeek V4.1免费用，OpenCode三步搞定
date: 2026-12-18 18:00:00
tags: [公众号文章, OpenCode, DeepSeek, 免费AI, 免费大模型]
categories: [公众号文章]
permalink: opencode-deepseek-v41-free-20261218/
cover: https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261218-opencode-cover.jpg
---


大家好，我是程序员晚枫。

**OpenCode 官方账号在 2026 年 12 月 15 日发了一条推文：「DeepSeek V4.1 Flash 1214 is now free in OpenCode」，也就是 DeepSeek V4.1 Flash 1214 这一档模型，现在可以在 OpenCode 里免费用。** 这条推文下面挂着 160.4 万浏览、2.1 万赞、5158 次收藏。

入口我放在最前面，你自己就能核对，不用等我转述：

> [OpenCode 官方模型文档（免费档和价格表都在这一页）：https://opencode.ai/docs/console/models/](https://opencode.ai/docs/console/models/)

![OpenCode 官方账号推文：DeepSeek V4.1 Flash 1214 is now free in OpenCode，发布于 2026 年 12 月 15 日 20:03，160.4 万浏览](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261218-opencode-tweet.jpg)

*图片来源：OpenCode 官方账号 2026-12-15 推文截图（本期素材原图裁剪，只保留官方主帖）；互动数字以你打开的页面为准。*

先把范围说清楚，免得白跑一趟：**免费的是模型列表里名字带 Free 的那一档，不是所有 DeepSeek 模型，也不是所有平台都能免费调。** 官方文档写的是「限时免费」，没有给截止日期。另外交代一句，这篇我没有做模型效果的实测横评，只讲三件事：免费的是哪一档、怎么把它选上、哪几个坑最容易踩。

<!-- more -->

## 一、免费的是哪一档：名字后面要带 Free

OpenCode 的模型列表里，DeepSeek V4.1 Flash 1214 同时挂着四个条目，**只有第一行免费**。价格按官方文档口径，单位是**每 100 万 token**：

| 档位 | 模型 ID | 输入 | 输出 | 缓存读 |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 Free | `deepseek-v4.1-flash-free` | Free | Free | Free |
| DeepSeek V4.1 Flash 1214（限时 60% off） | `deepseek-v4.1-flash` | ~~$0.30~~ $0.12 | ~~$1.20~~ $0.48 | ~~$0.006~~ $0.0024 |
| DeepSeek V4.1 Flash 1214 Fast | `deepseek-v4.1-flash-fast` | $0.60 | $2.40 | $0.012 |
| DeepSeek V4.1 Flash 1214 Ultra Fast | `deepseek-v4.1-flash-ultra-fast` | $1.20 | $4.80 | $0.024 |

免费这一档，官方文档的原话是这两句：

> DeepSeek V4.1 Flash 1214 Free is free on OpenCode for a limited time. Its provider follows a zero-retention policy and does not use your data for model training.

翻过来是两个信息点：**一是限时免费；二是这一档的提供方走零留存策略，不会拿你的数据去训练模型。** 后面这条对写代码的人可能比价格还重要——你贴进去的项目代码、报错日志，不会被拿去喂模型。

但短板也藏在这段话里：**官方只写了 for a limited time，没写哪天结束。** 我 2026 年 12 月 18 日打开文档时，它还在免费列表里；等你翻到这篇的时候，可能已经被收回去了。所以别把这一档当成长期免费额度去规划项目，更别把关键流程只绑在它身上。

上面 Fast 和 Ultra Fast 两档，官方也专门标了 temporary，属于临时上线、限时可用。**同一个模型名，四种价格，选错一行就是按 token 扣钱。**

## 二、三步选上：装好、/connect、/models

先交代 OpenCode 是什么：**一个开源的编程智能体（coding agent），有终端、桌面应用和网页三种界面。** 官网入门页给了多种安装方式，最省事的是这一行：

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

习惯 Node 生态的，用 npm 装也行：

```bash
npm install -g @opencode/cli
```

系统要求顺带说一句，免得装完打不开：macOS、Linux、Windows 都支持，ARM64 和 x64 都有包；**但 x64 的 CPU 必须支持 SSE4.2 和 POPCNT，Intel 芯片的 Mac 还额外需要 AVX**，Core 2、Athlon II 这类老 CPU 跑不了，官方也不提供对应版本。Windows 的包管理器不在支持范围内。

装好之后，官方文档的 How it works 就三步：

1. **登录 OpenCode 控制台**，按提示补充账单信息和额度。
2. **在终端界面输入 `/connect`，选择 OpenCode，用你的 OpenCode 账号登录。**
3. **再输入 `/models`，在模型列表里选 DeepSeek V4.1 Flash 1214 Free。**

![三步流程：装好并打开、输入 /connect 选 OpenCode 登录、输入 /models 选 DeepSeek V4.1 Flash 1214 Free](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261218-opencode-flow.jpg)

*图：先登录 OpenCode，再选带 Free 的模型 · 晚枫自制插图。*

这里有个地方我必须说清楚：**官方三步的第一步写的是「添加账单详情和额度」，那是 Console 付费模型的通用流程，文档并没有单独说明免费档是否必须充值。** 我的建议是按顺序来——先装、先登录、先打开 `/models` 看免费档能不能选上，**别一上来就往里充钱**。能不能直接用上，以你账号里实际显示的界面为准。

## 三、四个坑，踩中任何一个都白跑

![四条边界：只有带 Free 的那一档免费、限时没给截止日、只能在 OpenCode 里用、要登录也可能要填账单信息](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261218-opencode-checklist.jpg)

*图：免费是真的，但范围就这几行字 · 晚枫自制插图。*

**第一，只认带 Free 的那一行。** 列表里名字不带 Free 的，都是按 token 计费的付费档，包括正在打折的标准档。选完可以在模型选择器里再确认一眼 ID 结尾有没有 `-free`。

**第二，别把它当免费 API 往外接。** 官方文档写得很直接：免费档的聊天模型需要在 OpenCode 里使用，想在别的客户端里调，得走付费模型或者 OpenCode Go 订阅。也就是说「我拿这个去接自己的脚本，24 小时跑批」这条路，现在是不成立的。

> [OpenCode 官方模型文档（Endpoints 一节写明免费档的限制）：https://opencode.ai/docs/console/models/](https://opencode.ai/docs/console/models/)

**第三，别把 Console 和 Go 混成免费。** OpenCode Console 是按量付费，用多少扣多少；OpenCode Go 是 10 美元一个月的订阅。这两条路都不属于这次的免费活动，付费前先看自己账户的计费方式。

**第四，列表里找不到免费档，先看看是不是被自己关掉了。** 官方留了一个开关：设置环境变量 `OPENCODE_DISABLE_FREE_MODELS=1`，就会在 OpenCode 里隐藏免费模型。如果你之前为了别的需求设过它，记得清掉再去看列表。

顺带补一个细节：官方文档提到，使用记录里可能出现 Haiku、Nano、Flash 这类低成本模型，那是 OpenCode 用来自动生成会话标题的，并不是你在用的主力模型。看到账单里有零碎扣费先别慌，分清是哪一类调用再判断。

## 四、和我之前那篇 DeepSeek 免费渠道，有什么区别

今年 8 月我写过一篇讲 DeepSeek V4 Flash 免费用的文章，当时一口气整理了 6 个渠道。这次的免费和那篇有三点不一样：

| 对比项 | 之前那篇（V4 Flash） | 这次（V4.1 Flash 1214 Free） |
|---|---|---|
| 模型版本 | DeepSeek V4 Flash | DeepSeek V4.1 Flash 1214 |
| 免费入口 | 6 个渠道，含客户端和网页 | 只有 OpenCode 这一个入口 |
| 能不能接到别处 | 部分渠道能拿到 API key | 官方明确：只能在 OpenCode 里用 |
| 有没有截止日 | 各渠道规则不同 | 只写「限时」，没给日期 |

> [免费用 DeepSeek V4 Flash：6 个渠道实测（站内原文）：https://www.python4office.cn/ads/deepseek/260805-免费用DeepSeek-V4-Flash-6个渠道实测/](https://www.python4office.cn/ads/deepseek/260805-免费用DeepSeek-V4-Flash-6个渠道实测/)

**说白了，这次的免费更「窄」：一个平台、一个模型档、限时开放。** 但它给的是新版本的 Flash 档，对本来就在用 OpenCode 的人来说，属于白捡的一次升级；对还没装的人来说，成本是装一个开源工具，而不是充一笔钱。

大家都是靠薅免费额度过日子的，看到 free 就想冲，我懂。但冲之前记住一句：**免费的额度适合拿来试错，不适合拿来跑你唯一的正事。** 哪天官方把档位撤了，你的项目不能跟着一起停。

## 五、选上之后，先跑一件你自己的真活

别只发一句「你好，你能干什么」。挑一个你手上真实存在、又有点烦的任务，才知道这一档到底合不合你用。

比如你每个月都要整理一份表格，可以这样开口：

> 我接下来会贴一段 CSV 数据。你先只看列名和前三行，告诉我你打算怎么统计、需要我确认哪几个口径，先别写代码。等我确认之后，你再给 Python 脚本，能用标准库解决的就别引额外依赖，脚本要能直接运行，遇到缺失值先问我怎么处理。

先让它讲思路、再让它动手，比一次拿到一百行代码好检查得多。这套问法在哪个模型档上都通用，换成付费档也一样用。

涉及公司数据、客户信息的内容，先确认自己有没有权限往外传。**AI 能替你写脚本，不能替你承担泄露资料的责任。**

💬 来评论区聊聊：**你会用这个免费档跑什么——写脚本、读代码，还是整理文档？** 已经在 OpenCode 里选上的，回个「1214」，我看看多少人和我一样在薅这一档。

想一起练 AI、卡住了有人交流，可以来我的学习群：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)。

**科技不高冷，AI很好用。**

我是晚枫，关注我，带你一起玩AI！

### 参考链接

- [OpenCode 官方模型文档（免费档、价格表、使用步骤）：https://opencode.ai/docs/console/models/](https://opencode.ai/docs/console/models/)
- [OpenCode 官方入门文档（安装与三种界面）：https://opencode.ai/docs/](https://opencode.ai/docs/)
- [OpenCode 官网：https://opencode.ai/](https://opencode.ai/)
- [OpenCode 官方推文原帖：https://x.com/opencode/status/2132808706794668426](https://x.com/opencode/status/2132808706794668426)
- [免费用 DeepSeek V4 Flash：6 个渠道实测（站内往期）：https://www.python4office.cn/ads/deepseek/260805-免费用DeepSeek-V4-Flash-6个渠道实测/](https://www.python4office.cn/ads/deepseek/260805-免费用DeepSeek-V4-Flash-6个渠道实测/)

## 相关阅读

- [AI 圈公开的秘密：DeepSeek V4 Flash 可以免费用](https://mp.weixin.qq.com/s/KNTw9mCUcTMzcPIwNkgPVg)
- [分享一个免费用DeepSeek V4 Flash的方法](https://mp.weixin.qq.com/s/tI3W13T1-MvYbSYn3vAQGA)
- [其实GPT可以免费用，16G内存就能跑](https://mp.weixin.qq.com/s/AAFd4UvkxvlN_ahWs1CAJQ)
- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/s/VoULSYCOVP_ftafJPLcGcQ)

*本文由[晚枫写作搭子skill：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner)写作，标题、配图、结构、排版均由它完成。*
