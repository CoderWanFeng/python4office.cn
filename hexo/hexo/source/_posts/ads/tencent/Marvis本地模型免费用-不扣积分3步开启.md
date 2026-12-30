---
title: Marvis本地模型免费用，不扣积分，3步开启
date: 2026-12-01 12:00:00
tags: [公众号文章, Marvis, 本地模型, 免费福利, AI办公]
categories: [公众号文章]
cover: https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261201-marvis-local-model-wechat-cover.jpg
---

大家好，我是程序员晚枫。

昨天分享了WorkBuddy的本地模型，评论区有人问：**有没有专门针对Marvis的本地部署？**

今天就说个更直接的：**Marvis自己就带了一个本地模型，跑在你自己的电脑上，不消耗任何会员积分。**

官方原生功能，不用折腾第三方模型、配密钥、改复杂配置。我发现很多人没注意到Marvis设置里的这个选项——尤其是有本地部署需求的朋友。

不过得先讲清楚：**这个“不扣积分”换的是“专属能力”。** 它是Marvis的核心功能本地化，不是通用大模型，目标是“让Marvis在你电脑上独立干活”。

![Marvis客户端左下角头像菜单，里面有「设置」入口](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261201-marvis-local-model-menu.png)

*图：点开左下角头像，「设置」就在菜单里 · 来源：Marvis客户端实测截图，V2.3.0版，截于2026-11-30*

<!-- more -->

![本期封面：Marvis本地模型，不扣积分](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261201-marvis-local-model-wechat-cover.jpg)

*图：本期公众号封面，与口播视频画面同源 · 2026-12-01*

这条内容我也录成了口播视频，懒得看字的直接点开：

<iframe src="//player.bilibili.com/player.html?bvid=BV1xv2NzVE2t&page=1&autoplay=0" scrolling="no" border="0" frameborder="no" framespacing="0" allowfullscreen="true" width="100%" height="480"> </iframe>

*视频：《Marvis本地模型免费用，不扣积分，3步开启》· B 站 [BV1xv2NzVE2t](https://www.bilibili.com/video/BV1xv2NzVE2t/)*

🎬 **这条口播视频，是用「晚枫自动剪视频-Pro」自动剪出来的**——画面包装、动效和字幕都由它逐句生成，声音是我本人原声。

> [晚枫自动剪视频-Pro · 电脑浏览器打开，直接用：https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj](https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj)

先把结论说完：**它省的是会员积分，不是配置要求。** 活儿简单、要求不高，它够用；要复杂的推理，你得看自己电脑的硬件——毕竟是Marvis自己的模型，不是通用开源模型。知道这个前提，再往下看。

---

## 一、先明白：这是Marvis专属的“免费”

同样是本地部署，Marvis的这个选项和WorkBuddy的有什么不一样？咱用表格说清楚：

| | Marvis本地模型 | WorkBuddy本地模型 |
|---|---|---|
| 消耗 | **不扣会员积分** | **不扣积分** |
| 算力在哪 | **你自己的电脑** | **你自己的电脑** |
| 能力 | Marvis核心功能（文档分析、问答） | 通用模型 |
| 成熟度 | 正式功能（非Beta） | Beta版 |

页面上的原话是「下载并管理Marvis本地运行的AI模型」，翻译一下：**专为Marvis定制的本地化能力，牺牲一点通用性，换掉全部积分消耗。**

![Marvis设置里的模型页面，「本地模型」卡片和下载入口](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261201-marvis-local-model-settings.png)

*图：设置 → 模型 → 本地模型，右侧是下载入口 · 来源：Marvis客户端实测截图，截于2026-11-30*

补充一句：“本地”不是“随便装”——这个模型是Marvis官方优化过的，专门适配它的功能，所以能直接跑，不用你自己搭环境。

说白了，积分是有限的，会员也是按月买的，现在有个机会把常用的Marvis操作搬到本地，不花额外的钱，这个入口值得花三分钟摸清楚。

## 二、三步打开，全在Marvis设置里

不需要懂命令行，会点鼠标和键盘就行。

1. **打开Marvis，点左下角你的头像。** 菜单拉出来，「设置」就在中间偏上的位置，很显眼。
2. **进「设置」，左边栏找「模型」。** 左边栏分「设置 / 功能 / 数据管理」三组，「模型」在「功能」这组，不是难找的地方。
3. **找到「本地模型」，点右边那个下载图标。** 下载、解压、环境准备，Marvis会自动处理，你不用管细节。

装完之后，它会自动出现在模型选择器里。之后在对话窗、文档摘要、问答里，选中「本地Marvis模型」，就能开始干活了。

![Marvis对话窗的模型选择器，列出各档位模型](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261201-marvis-local-model-picker.png)

*图：对话窗的模型选择器，本地模型装好后会出现在这里 · 来源：Marvis客户端实测截图，截于2026-11-30*

一个提醒：选本地模型前，看一眼右边的“消耗倍数”——虽然不扣积分，但如果是有任务的话，建议在你电脑闲的时候跑，别影响日常使用。

## 三、说清楚：它能做什么，不能做什么

这一节是我最想让你看的，别光看免费，也知道它的边界。

**第一，它是Marvis专属。** 别拿它跟通用大模型比，它的任务就是处理Marvis的文档、问答、笔记，专门的活儿做得好。

**第二，下载要等它准备。** 装完第一次跑，可能要等它加载模型——小模型加载快，大的会慢一点，别指望点完秒开。

**第三，能力确实不如云端付费版。** 官方没给跑分，我实测的体感是：整理文档、常规问答，它够；复杂的长文档推理、跨文档关联，它会有点慢。

**第四，本地运行不联网。** 这个是优势：处理敏感文档、不想走云端，它能用；但也意味着不能获取最新信息，别自己脑补它联网了。

**第五，不扣积分不等于不占资源。** 本地模型跑在你的电脑上，吃的是内存和CPU（或NPU）。老机器跑起来可能会有点热，这个心理准备先打好。

## 四、什么人适合先用它

我给你一张对照表，对号入座就行，看看你是不是需要这个功能：

| 你的情况 | 建议 |
|---|---|
| 用Marvis处理私人/敏感文档 | 本地模型够用，先拿它顶 |
| 会员积分快用完了，活儿还得干 | 直接切本地模型，别停 |
| 要分析普通长度的文档、做常规问答 | 本地模型没问题，省积分 |
| 要处理超长文档、复杂推理 | 云端模型，本地模型不够用 |
| 要联网查最新信息、实时数据 | 云端模型，别用它 |
| 拿客户资料做测试 | 本地模型更安全，先试它 |

再补一句我自己的用法：**能用本地模型顶的，先顶；顶不住的，再花积分。** 会员是有限的，你的电脑资源是已经付过电费的（或者说已经买了的）。

顺便交代一下我自己的配置，免得有人照着装却找不到入口：MacBook Pro 14 英寸，Apple M5 芯片，16 GB 内存，macOS Tahoe 26.6.2（序列号已打码）。能正常跑起来，加载速度大概1分钟左右。

![我的电脑配置：MacBook Pro 14 英寸，Apple M5，16 GB 内存](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261201-marvis-local-model-specs.png)

*图：我本机的配置，序列号已打码 · 来源：本人电脑的「关于本机」截图*

我了解到，有些朋友的电脑配置偏低，客户端里可能压根看不到这个「本地模型」的选项。能不能用、什么时候出现，最终还是看你的机器配置和客户端当天的版本，**以你那边实际界面为准。**

配置实在带不动也别急，本地跑不了，不代表没得用。Marvis本身的云端模型足够用，而且还有免费的会员额度，不用硬扛。

## 五、装好了先别闲着：三个练手任务

很多人装完本地模型就放着，第二天连入口都忘了。给你三个不费力的任务，五分钟就能试出它的水平：

**第一个，整理文档。** 把一段粗糙的会议记录丢给它，让它整理成「结论 + 待办 + 风险 + 责任人」四段。这类活儿它做得不错，也最省积分。

**第二个，问答优化。** 问它一个文档里的问题，让它用简洁的话讲清楚，然后再用更口语化的话讲一遍。

**第三个，重点提取。** 从一篇长文档里，提取出三个你认为最重要的点。这类创作型的小活儿，本地模型的表现会给你一个直观的能力刻度。

三个都试完，你大概就知道Marvis的本地模型能不能带动你日常的活了。

---

💬 **来评论区聊聊**

你都用Marvis的本地模型干了什么？是整理文档、做问答，还是试了两句发现不够用？

评论区打出来，我挑几个典型场景，下一篇写成能直接复制的提示词。

想马上试的，先把这句复制给Marvis本地模型：

```
把下面这段会议记录整理成 4 部分：结论（1条）、待办（3条，含责任人）、风险（1条）、重点提取（3条），不要自己补内容，只整理。
```

**科技不高冷，AI很好用。**
我是晚枫，关注我，带你一起玩AI！

### 参考链接

- [Marvis官网：https://www.marvis.com/](https://www.marvis.com/)
- [Marvis会员福利：免费领取会员额度教程，https://mp.weixin.qq.com/s/xxx](https://mp.weixin.qq.com/s/xxx)
- [晚枫自动剪视频（免费版）SkillHub发布页：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-mograph](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-mograph)

## 相关阅读

- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzI2Nzg5MjgyNg==&action=getalbum&album_id=4586425053705060352#wechat_redirect)
- [Marvis做视频，简单到3步就出片](https://mp.weixin.qq.com/s/xxx)
- [Marvis会员过期了？用本地模型顶一下](https://www.python4office.cn/ads/ai/tools/marvis/20261201-marvis-local-model/)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
