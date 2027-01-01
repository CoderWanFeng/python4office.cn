---
title: 1.1万次下载，晚枫数字人接上阿里HappyWan，4K也能做了
date: 2026-12-20 23:58:00
tags: [公众号文章, 数字人, Skill, HappyWan, 千问, AI视频, MiniMax]
categories: AI工具评测
permalink: wanfeng-digital-human-happywan-20261220/
cover: https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261221-dh-happywan-cover-v3.jpg
description: 阿里 HappyWan 12 月 8 日发布、12 月 16 日晚上线 4K/HDR；晚枫数字人 Skill v2.3.0 把 HappyWan 接进了路线二，和 MiniMax H3 二选一。两平台累计 1.1 万多次下载，附 WorkBuddy、SkillHub 和 GitHub 三个使用入口、两档价格、成本估算和对话选择示意。
---

![文章封面](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261221-dh-happywan-cover-v3.jpg)

大家好，我是程序员晚枫。

**阿里 12 月 8 日发布的 HappyWan，12 月 16 日晚上线了 4K 和 4K HDR；12 月 20 日深夜，我给「晚枫数字人」Skill 也接上了这个后端。**

现在「晚枫数字人」做长视频，画面后端可以二选一：**MiniMax H3（默认）**，或者**千问AI平台的 HappyWan**。使用时会提示你选模型，你按需求选择就行，后面的制作流程由技能继续处理。

**「晚枫数字人」在两个平台合计下载了 11493 次（截至 2026 年 12 月 21 日）。** 这是平台计数，不是付费人数；等你看到这篇时，数字应该又增加了。

![晚枫数字人两个平台数据：WorkBuddy 开放平台 2,132 次使用、2,076 人安装，SkillHub 9,361 次下载](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261221-dh-happywan-stats-combined.jpg)

*图：截至 2026 年 12 月 21 日，WorkBuddy 开放平台显示 2132 次使用、2076 人安装，SkillHub 显示 9361 次下载，两处合计 11493 次；平台页面实截，最新数字以各页面为准。*

**想先用起来，不用等看完文章，三个入口放这里：**

用 WorkBuddy 的，先打开这个开放平台链接，按页面提示查看、添加或使用「晚枫数字人」：

> [晚枫数字人 · WorkBuddy 开放平台：https://www.workbuddy.cn/share/asset?shareCode=IGTPKJPACSm6mEPuWOkRjN&sig=6WkK2mrNhyQAEksY](https://www.workbuddy.cn/share/asset?shareCode=IGTPKJPACSm6mEPuWOkRjN&sig=6WkK2mrNhyQAEksY)

想从 SkillHub 安装到自己的 AI 工具里，就走这个入口：

> [晚枫数字人 · SkillHub（已下载 9361 次）：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human)

SkillHub 页面提供了安装提示词，复制给支持 Skill 安装的 AI 工具即可：

```markdown
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_bf8c5b73/wanfeng-digital-human。
```

熟悉 GitHub 的，可以直接去下载或克隆开源代码，按仓库里的说明安装：

> [晚枫数字人 · GitHub 开源源码：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human)

其他晚枫自研 Skill 的入口，都汇总在这里：

> [晚枫 Skill 使用索引（WorkBuddy / SkillHub / GitHub 入口汇总）：https://www.python4office.cn/wanfeng-skills/](https://www.python4office.cn/wanfeng-skills/)

装好后，提供自己的照片和文稿，按提示选 MiniMax H3 或 HappyWan，**先看报价，确认后再生成**。下载次数不代表这次 HappyWan 更新的使用人数。可用版本和使用权益以各渠道说明为准，生成费用以实际报价和账单为准。

一句话总结这次更新：

| 变了什么 | 没变什么 | 默认推荐 |
| --- | --- | --- |
| 路线二新增 HappyWan 画面后端，支持 4K/HDR | 两条路线、切段逻辑、报价流程、产物目录都不变 | 没特别理由，仍用 MiniMax H3 |
| 想用 HappyWan，就在对话里按提示选它 | 路线一 4–10 秒短片依旧 0 元 | 点名千问/阿里云、已有额度或要 4K/HDR 再选 HappyWan |

<!-- more -->

* * *

## 01 HappyWan 是什么：45 秒、70 个素材、4K/HDR

![HappyWan 官方品牌字标与「万千想象，快乐发生」标语，搭配官网深色点阵背景](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261221-happywan-official-brand.jpg)

*图：根据 [HappyWan 官网：https://www.happywan.cn/](https://www.happywan.cn/) 的官方字标与背景素材整理的品牌展示图，非模型生成效果示例。*

先把热点本身说清楚。

据 IT之家 12 月 8 日报道，阿里巴巴当天凌晨正式推出新一代 AI 视频生成模型 HappyWan：**单次原生生成最长 45 秒**，一次最多能接收 **70 个参考素材**（50 张图片、10 段视频、10 段音频），API 价格最低 **每秒 0.3 元**，按 45 秒算一条成片 13.5 元起。官方介绍里还提到支持数十种语言与方言、时间戳精准编辑、智能时长和视频续写。

12 月 17 日 IT之家又报道：**12 月 16 日晚，HappyWan 上线了 4K 与 4K HDR 模式**，支持原生 UHD 和 DCI 4K 直出，4:4:4 色度采样、10-bit 色深，4K HDR 进一步拓宽了明暗与色彩范围，给后期调色留出空间。

这两条消息，和数字人有什么关系？

数字人视频的核心诉求就三个：**人物稳定、口型对齐、画面清楚**。HappyWan 最长能单次出 45 秒、最高能出 4K HDR，对做长口播的人来说，是多了一个「画质上限更高」的选择。

但我得把丑话说在前面。IT之家 12 月 8 日的报道里也原样放了官方的一段自述：

> 在空间一致性、镜头切换间的人物站位等细节上，HappyWan 仍有进步空间。

说白了，模型很强，但不是没有短板；数字人又特别吃「人物一致性」这碗饭，所以我没有把它设成默认，而是做成了和 MiniMax H3 并排的第二个后端。**想不想用、值不值得用，你自己看完价格和场景再决定。**

* * *

## 02 晚枫数字人加了什么：路线二多一个画面后端

「晚枫数字人」现在有两条路线，这次只动了路线二：

| | 路线一 · 零成本短片 | 路线二 · 长视频 |
| --- | --- | --- |
| 长度 | 4–10 秒 | 30 秒以上 |
| 花费 | 0 元（用 WorkBuddy 自带积分） | 按秒计费，视频 0.16 元/秒起 |
| 密钥 | 不用填 | 按后端配 Key |
| 画面后端 | WorkBuddy 自带积分能力 | **二选一**：MiniMax H3 / HappyWan |

路线二之前只有 MiniMax H3 一个画面后端；现在多了一个 HappyWan，两个后端并排：

| | MiniMax H3 ★默认 | HappyWan（千问AI平台） |
| --- | --- | --- |
| 平台 | MiniMax 开放平台 | 千问AI平台（DashScope） |
| Key | `MINIMAX_API_KEY` | `DASHSCOPE_API_KEY` |
| 档位数 | 4 个 | 2 个 |
| 最高分辨率 | 2K | 4K + HDR（仅优速档） |
| 输出单价 | 0.16–0.80 元/秒 | 0.30–3.80 元/秒 |
| 什么时候用 | 没特别理由就默认用它 | 点名千问/阿里云、已有账号额度，或明确要 4K/HDR |

![路线二的两个画面后端：MiniMax H3 默认，HappyWan 优速档支持 4K HDR；共同流程为切段、逐段生成、贴回原始音轨、拼接](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261220-dh-happywan-backends-mograph-v2.jpg)

*图：路线二两个画面后端对比与执行流程 · 晚枫自制插图（写作搭子 mograph 风格）· 内容来源：晚枫数字人 Skill v2.3.0（wanfeng-digital-human）· 2026-12-20*

一句话：**MiniMax H3 负责「便宜、档位多、成熟」，HappyWan 负责「4K/HDR、千问生态」。**

* * *

## 03 价格摊开说：两档、按秒计、没有免费额度

HappyWan 在晚枫数字人里有 2 个档位，下面是华北 2（北京）地域的**输出单价**：

| 档位 | 模型 | 分辨率 | 输出单价 | 说明 |
| --- | --- | --- | --- | --- |
| **HappyWan 标准档** ★推荐 | `happywan` | 480P / 720P / 1080P | 0.30 / 0.60 / 1.20 元/秒 | 输入输出同价，计费简单、单价低 |
| HappyWan 优速档 | `happywan-prime` | 480P / 720P / 1080P / 4K / 4K-HDR | 0.45 / 0.90 / 1.80 / 3.30 / 3.80 元/秒 | 生成更快，唯一支持 4K 与 HDR |

![HappyWan 两档价目表：标准档 0.30/0.60/1.20 元每秒，优速档 0.45/0.90/1.80/3.30/3.80 元每秒](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261220-dh-happywan-pricing-mograph-v2.jpg)

*图：HappyWan 两档输出单价（华北2·北京）· 晚枫自制插图（写作搭子 mograph 风格）· 数据来源：晚枫数字人 Skill references/happywan.md 与千问AI平台文档 · 2026-12-20*

计费口径有几条要记清楚：

- 输入视频和输出视频分别按秒计费，单价由输出分辨率决定；**数字人场景只喂参考图和参考音频、没有输入视频，所以实际只付输出费**；
- 失败任务不收费；
- **没有免费额度**，HappyWan 系列模型均无免费额度；
- 单次最短请求 2 秒，段时长不足 2 秒也按 2 秒计费；
- 以上是北京地域的价格，其他地域单价不同（比如新加坡约为 1.249 倍）；
- 报价表里的 `4K-HDR` 在接口侧会拆成 `resolution=4K` + `dynamic_range=hdr`，脚本自动拆，命令里直接写 `--resolution 4K-HDR`。

价格以千问AI平台实际账单为准，上面是写进 Skill 报价逻辑的口径，不是我自己编的。

* * *

## 04 怎么切过去：不用记命令，跟着提示选就行

**你不需要先研究技术原理，也不用记一串参数。** 在 WorkBuddy 里告诉「晚枫数字人」你要做什么，提供照片和文稿，技能会提示你选择：这次用 **MiniMax H3**，还是 **HappyWan**？

日常口播、先看性价比，就选默认推荐的 MiniMax H3；想试 HappyWan，或者明确需要 4K / HDR，就选 HappyWan，再按提示确认档位和画质。**4K / HDR 只有 HappyWan 优速档支持**，别把它和标准档混了。

![晚枫数字人模型选择模拟对话：用户提供照片和文稿，按提示选择 MiniMax H3 或 HappyWan，先看报价再确认生成](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261221-dh-model-choice-chat.jpg)

*图：选择 MiniMax H3 或 HappyWan 的模拟对话 · 晚枫自制插图（写作搭子 mograph 风格）。这是沟通方式示意，不是真实客户端截图，实际提示和界面以你使用时为准。*

想切到 HappyWan，你直接回复一句就够了：

> 这次用 HappyWan，先给我报价，不要生成。

后面需要补什么素材、还缺哪些账号授权，按提示处理。**先看清费用，确认后再开始；第一次先试一小段，满意了再做完整视频。** 你负责选模型、看报价、检查成品，不用自己研究怎么切段、怎么拼接。

* * *

## 05 说句实在话：这几个边界，我先摊开

**第一，HappyWan 没有免费额度，而且比 H3 贵。**

大家都是按秒付费，没必要绕弯子。按连续时长粗算，30 秒和 45 秒的画面输出费用大概是这样：

| 方案 | 单价 | 30 秒 | 45 秒 |
| --- | --- | --- | --- |
| MiniMax H3 品质档 · 2K | 0.80 元/秒 | 24 元 | 36 元 |
| HappyWan 标准档 · 1080P | 1.20 元/秒 | 36 元 | 54 元 |
| HappyWan 优速档 · 1080P | 1.80 元/秒 | 54 元 | 81 元 |
| HappyWan 优速档 · 4K | 3.30 元/秒 | 99 元 | 148.5 元 |
| HappyWan 优速档 · 4K-HDR | 3.80 元/秒 | 114 元 | 171 元 |

![30秒/45秒成本粗算：H3品质档2K 24/36元；HappyWan标准档1080P 36/54元；优速档1080P 54/81元、4K 99/148.5元、4K-HDR 114/171元](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261220-dh-happywan-cost-mograph-v2.jpg)

*图：按连续时长 × 单价粗算的画面输出费预估 · 晚枫自制插图（写作搭子 mograph 风格）· 数据来源：晚枫数字人 Skill 价格表，实际分段按每段秒数计、语音费另计 · 2026-12-20*

**这是预估，不是最终账单。** 实际分段后按每段实际秒数计，最短 2 秒起算；语音合成费如果走 MiniMax 还要另计。想省钱，日常口播用 H3 品质档 2K 或 MiniMax 轻量档，4K-HDR 留给真正需要银幕质感的少数镜头。

**第二，4K 和 HDR 只有优速档才有。** 标准档最高只到 1080P；4K 是 3.30 元/秒，4K-HDR 是 3.80 元/秒。一条 45 秒的 4K-HDR 片子，光画面就要 171 元，这还不算语音费。**如果只是发短视频平台，1080P 足够，不必为 4K 多付两三倍的钱。**

**第三，切到 HappyWan 只是换画面后端，声音还是老路子。** 声音合成仍然走 MiniMax 或本机，所以两个 Key 可能都要有。这个我在 Skill 的报价阶段也会提示，别以为换到千问就只用配一个 Key。

**第四，素材体检更细，不达标会被接口直接拒。** 图片 jpg/png/bmp/webp/heic/heif/tiff/gif，单边 240–8000 px，宽高比不超过 8:1，单张不超过 30 MB，最多 50 张；音频 wav/mp3，每段 2–45 秒，不超过 15 MB，最多 10 段；参考图片、视频、音频合计不超过 70 份。体检脚本会先拦，别跳过体检硬跑——路线二每生成一段都是真扣钱。

**第五，三条小提醒：** 报「未知的千问AI平台地域」就是 `DH_HAPPYWAN_REGION` 拼错了；任务一直 `PENDING` 是在排队，**不是失败**，别重复提交，等 15 秒再查；返回的 `video_url` 24 小时后就失效，脚本会自动下载到本地，手工调接口记得及时转存。

**最后，版本同步这件事也说清楚。** 这次更新是 v2.3.0，我本地仓库已经更新到这个版本；GitHub 和 SkillHub 上的展示页面有同步延迟，你看到的版本和更新以页面实际显示为准。

* * *

## 06 怎么选：三句话对号入座

| 你的情况 | 建议走法 |
| --- | --- |
| 只是想试试数字人，不想花钱 | 路线一 · 零成本短片（4–10 秒，WorkBuddy 积分，0 元） |
| 30 秒以上口播，看性价比 | 路线二 · MiniMax H3（默认品质档 768P / 2K） |
| 已经开了千问AI平台、有余额，或点名要用阿里云 | 路线二 · HappyWan 标准档（480P/720P/1080P） |
| 要 4K / HDR，给大屏、品牌片或后期调色留空间 | 路线二 · HappyWan 优速档（4K 或 4K-HDR） |

想自己试，照这 4 步来：

1. 把「晚枫数字人」Skill 更新到 v2.3.0，源码在 "[wanfeng-digital-human · GitHub：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human)"，SkillHub 发布页在 "[晚枫数字人 SkillHub 发布页：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human)"；
2. 在 WorkBuddy 里提供自己的照片和文稿，告诉它要做数字人视频；
3. 按提示选择 MiniMax H3 或 HappyWan，确认画质，先看素材检查结果和费用预估；
4. 需要补充的素材或账号授权按提示处理，确认费用后先试一小段，满意再做完整视频。

也可以直接在 WorkBuddy 里让 AI 帮你走流程，复制这段话就行：

```markdown
用晚枫数字人，帮我用这张正脸照和这份文稿做一条视频。先提示我选择 MiniMax H3 或 HappyWan，再给我素材检查结果和费用预估，等我确认后再生成。
```

* * *

## 最后

阿里从 12 月 8 日发布 HappyWan，到 12 月 16 日晚上线 4K/HDR，中间只隔了 8 天；12 月 20 日，我把这个后端接进了「晚枫数字人」。技术更新快是好事，但**工具的价值不在于接了最多、最贵的模型，而在于你在动手之前，就知道哪一档适合自己、一共要花多少钱。**

零成本试水还是按秒出精品，两条路都在 Skill 里，你选。

💬 **来评论区聊聊**：你更在意数字人的画质，还是成本？如果做长视频，你愿意为 4K 多花多少钱？评论区说说，我看看大家的心理价位。

想一起练 AI、交流实战中遇到的问题，可以来我的微信学习群：

> [点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

**科技不高冷，AI很好用。**
我是晚枫，关注我，带你一起玩AI！

### 参考链接

- [IT之家：阿里巴巴推出 AI 视频生成模型 HappyWan：支持单次直出 45 秒视频，API 价格最低每秒 0.3 元：https://www.ithome.com/1/038/316.htm](https://www.ithome.com/1/038/316.htm)
- [IT之家：阿里 HappyWan 视频模型上线 4K 与 4K HDR 模式，号称实现银幕级质感成片交付：https://www.ithome.com/1/043/324.htm](https://www.ithome.com/1/043/324.htm)
- [千问AI平台 HappyWan 视频生成指南：https://platform.qianwenai.com/docs/developer-guides/video-generation/happywan-guide](https://platform.qianwenai.com/docs/developer-guides/video-generation/happywan-guide)
- [HappyWan 官网：https://www.happywan.cn/](https://www.happywan.cn/)
- [wanfeng-digital-human · GitHub：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human)
- [晚枫数字人 · WorkBuddy 开放平台：https://www.workbuddy.cn/share/asset?shareCode=IGTPKJPACSm6mEPuWOkRjN&sig=6WkK2mrNhyQAEksY](https://www.workbuddy.cn/share/asset?shareCode=IGTPKJPACSm6mEPuWOkRjN&sig=6WkK2mrNhyQAEksY)
- [晚枫数字人 SkillHub 发布页：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human)
- [千问AI平台：https://platform.qianwenai.com/](https://platform.qianwenai.com/)

## 相关阅读

- [下载 5000 多次，「晚枫数字人」我开源了，增加了长视频路线](https://mp.weixin.qq.com/s/WlaRqVkplgkH5_W3kxYMwg)
- [用 WorkBuddy 积分免费生成数字人：「晚枫数字人 Skill」发布新版本](https://mp.weixin.qq.com/s/SiIpxiOLsbz1I8gR6cPOFg)
- [晚枫自动剪视频Pro开源了，还有另外3个视频Skill，直接拿去用！](https://mp.weixin.qq.com/s/jBrraXZFLcX-Cggc-CPbgA)
- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/s/VoULSYCOVP_ftafJPLcGcQ)

---

*本文由[晚枫写作搭子skill：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner)写作，标题、配图、结构、排版均由它完成。*

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
