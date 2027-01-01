---
title: AI工具越用越慢？5种原因，我做了个免费AI加速器
date: 2026-12-31 09:00:00
tags: [公众号文章, Skill, AI工具, 电脑加速, 开源]
categories: AI工具评测
cover: https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-cover-v2.jpg
description: WorkBuddy 越用越慢、AI 回话要等半天，多数人第一反应是清缓存——我试了几次，一点用都没有。真正的原因是内存被几个 AI 客户端分光了，电脑一直在搬数据。今天我发布了开源 Skill「晚枫AI加速器」：macOS、Linux、Windows 三平台通用，在 WorkBuddy 技能页搜一下就能装（开放平台上也有分享页），别的 AI 工具把 GitHub 链接丢过去一句提示词也能装；先只读体检告诉你为什么慢，再给你立刻能做的提速动作，数据库和会话历史一律不碰。
permalink: ads/ai/tools/晚枫AI加速器/261231-WorkBuddy越用越慢-免费AI加速器/
---

![](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-cover-v2.jpg)

大家好，我是程序员晚枫。

先说一件用AI挺尴尬的事，你有这种情况吗？

我这台电脑跑 WorkBuddy，是那种**越用越慢**的慢：同一类需求，前几天几秒钟就出结果，后来要等半天；切个窗口卡一下，光标转好几秒才理我。

我一开始以为是 WorkBuddy 自己出了问题，要么就是模型变笨了。缓存删了几次，客户端也重启了好几回，**一点用都没有。**

后来我查了一圈数据才明白，**问题不在 WorkBuddy，也不在模型。**

一台 32 G 内存的 Mac，**交换空间用掉 88%**；装着的 AI 客户端有 8 个，光 WorkBuddy 和 另一个AI 两家数据就 36.9 G，同时开着的 4 个客户端常驻 8.1 G 内存。

是几个客户端一起把内存分光，系统忙着来回搬数据，没空干活。

听起来就很专业对吧？其实它有一套很成熟的解法，**只是没人告诉你该先做哪一步。**

所以我把这些提速方法做成了一个 Skill，叫「晚枫AI加速器」，今天刚发布，已经开源（MIT-0）。它干的事就一件：**先告诉你 AI 为什么变慢，再给你现在就能做的提速动作**。macOS、Linux、Windows 三个平台都能用，也不挑 AI 工具——你手上的 WorkBuddy、Qoder、Trae、Claude Code 这类，只要支持装技能就能跑。

![晚枫AI加速器封面：WorkBuddy 越用越慢，我做了个免费 AI 加速器](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-mg-cover2.jpg)

*图片来源：本文自制封面。*

**入口先放在这里，不用等看完文章：**

最省事的一条，是直接在 WorkBuddy 里搜：打开「专家·技能·连接器」，顶上选「技能」，搜索框里打「晚枫AI加速」，「推荐」和「SkillHub」两栏都能看到它，点卡片右边的加号装上。**全程不用复制命令，也不用碰终端。**

![在 WorkBuddy 技能页搜「晚枫AI加速」，推荐和 SkillHub 两栏都能看到](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-wb-search2.jpg)

*图：2026-12-31 在我自己的 WorkBuddy 5.13.2 里实拍 · 图片来源：本文截图。*

不在客户端里，也可以直接打开 WorkBuddy 开放平台上的分享页。页面上已经挂好了三条现成的提示词，比如「AI 工具越用越慢，查一下原因」：

> [晚枫AI加速器 · WorkBuddy 开放平台：https://www.workbuddy.cn/share/asset?shareCode=Ofc5cqpvVPhdI1dJsgXYKh&sig=JXObHCTN9suPTNzG](https://www.workbuddy.cn/share/asset?shareCode=Ofc5cqpvVPhdI1dJsgXYKh&sig=JXObHCTN9suPTNzG)

![晚枫AI加速器在 WorkBuddy 开放平台的分享页](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-wb-open.jpg)

*图：WorkBuddy 开放平台的分享页 · 图片来源：本文截图。*

用的是别的 AI 工具，就走下面这两个入口：

SkillHub 页面（可以复制安装提示词，也能下 Zip 包）：

> [晚枫AI加速器 · SkillHub：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-speed](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-speed)

GitHub 源码目录，MIT-0 开源，随便看随便改：

> [晚枫AI加速器 · GitHub：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-speed](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-speed)

我其他 Skill 的入口都收在这一页：

> [晚枫 Skill 使用索引：https://www.python4office.cn/wanfeng-skills/](https://www.python4office.cn/wanfeng-skills/)

下面讲三件事：AI 变慢的五种原因和对应的提速动作、怎么用一句话装上它，以及**它不做哪三件事**。最后一节最重要，别跳过。

## 一、慢下来有五种原因，每个都有对应的提速动作

大多数教程一上来就说「清缓存」。但我把自己这台机器的数据摊开之后才发现，AI 客户端变慢有五种完全不同的原因，而它们**在你这边只有一个体感：慢**。

| 为什么会慢 | 你的体感 | 立刻能做的提速动作 | 我这次实测 |
|---|---|---|---|
| 几个客户端同时跑，内存不够在换页 | 整台电脑都慢 | 只留一个主用，其余彻底退出 | 交换空间 88%，4 个客户端占掉 8.1 G |
| 工作区塞了几十万文件，每轮都在比对 | 问一句要等半天 | 换成只放当前项目的小目录 | WorkBuddy 索引与变更追踪 168.4 MB |
| 缓存、会话产物越堆越多 | 磁盘越来越紧 | 清缓存和旧日志，别手删数据目录 | Qoder 26.2 G、WorkBuddy 10.7 G |
| 性能诊断日志每秒都在写 | 一直轻微不顺 | 把轮转掉的旧日志清掉 | Qoder 日志 1.1 G、WorkBuddy 527.8 MB |
| 上下文太长、装了两份、残留没清 | 越跑越慢 | 卡的时候新开会话，旧版本删掉 | 单个会话产物 635.6 MB，4 款客户端有重复安装 |

**第一种最要紧，也最容易被跳过**：内存已经不够、系统在来回搬数据的时候，你做任何别的优化都看不出效果。而它通常不是某个客户端特别过分，而是**几个加起来的总量**——单看每一个都还行，加起来就爆了。我这 8.1 G 里，Qoder 的 5 G 加上 Trae 的 3 G 就是全部，另外两家各占 4.7 MB。

这里插一段大白话原理。理解了这个，你以后不用任何工具也能自己把速度找回来。

**你的内存其实是一张小桌子的桌面。** AI 客户端干活时，所有正在用的东西都得摊在桌面上。桌上东西一多，系统就偷偷把暂时不用的那部分从桌面收进抽屉——这个抽屉就是「交换空间」，它在磁盘上，比内存慢几十倍。等你又要用刚才那份，系统再把它从抽屉里翻出来放回桌面，同时把别的东西收进去。

**这个来回搬运就是换页。** 桌面只有 32 G，摊开的东西有几十 G，系统就只能不停搬。你看到的「点了没反应」「问一句等半天」，多数不是 AI 算得慢，**是它在搬东西。** 所以关掉一个不用的客户端，是真的会立刻变快——它不用再搬了。

我这次跑出来的报告里，排第一的建议不是清磁盘，也不是重装，就是这一条：**先关掉不用的客户端。**

![体检报告实截：排第一的提速建议](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-mg-report.jpg)

*图：2026-12-31 在我自己这台 Mac 上跑出的真实报告片段 · 图片来源：本文自制插图，卡内文字为脚本实跑输出。*

## 二、不用记命令，把链接丢给 AI 一句话就能提速

这个 Skill 有三种装法，都不需要你会命令行。

**装法一：WorkBuddy 里直接搜。** 就是开头那张图那条路：搜「晚枫AI加速」，点卡片右边的加号，不用复制任何东西。

**装法二：从 SkillHub 装。** 打开上面那个 SkillHub 页面，页面上直接给了安装提示词，复制发给你的 AI：

```markdown
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_bf8c5b73/wanfeng-ai-speed。
```

**装法三：从 GitHub 装，不挑工具。** 这是我最想讲的一条——**开源的意义就在这儿，你不用等我给你上什么平台。** 源码目录是整个 Skill 仓库里的一个文件夹，你把链接贴给 AI，让它自己去装，顺便把提速这件事一起交代给它：

```markdown
帮我装一个技能：仓库 https://github.com/CoderWanFeng/wanfeng-skills，
只取 skills/wanfeng-ai-speed 这一个目录，放进你的技能目录。
不确定放哪儿就先告诉我你的系统和技能目录路径，别自己猜。
装好之后跑一次只读体检，告诉我这台电脑跑 AI 为什么越来越慢，
然后按优先级告诉我该关什么、该清什么，先不要删任何东西。
```

最后两句是我建议你一定带上的：**先体检，别让它动手，让它把提速动作按顺序排给你。**

它一共就两个脚本，都只用 Python 标准库，不需要 `pip install` 任何东西：

```bash
python3 scripts/ai_speed_doctor.py     # 只读体检，不写不删
python3 scripts/ai_speed_clean.py --all --old-logs --residue --caches   # 预演，一个字节都不删
```

体检跑完你会拿到一份按优先级排好序的清单，每一条都写清楚「现象」和「建议怎么做」，不用你懂指标名。清理脚本**默认只列清单**：我这次跑出来的是旧日志 3 项 35 MB、进程残留 11 项不到 1 KB、Trae 缓存 980 MB，**合计可回收 1.1 GB**，最后一行写着「这是预演，什么都没有删」。

![清理预演清单：可回收 1.1 GB 与永不触碰的禁区](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261231-aispeed-mg-safe.jpg)

*图：预演输出与安全边界 · 图片来源：本文自制插图，数字为脚本实跑结果。*

三个平台我都做了处理，路径按你的系统自动生成，不是只写了 macOS 一套：

| 项 | macOS | Linux | Windows |
|---|---|---|---|
| 应用数据在哪 | `~/Library/Application Support` | `~/.config`、`~/.local/share` | `%APPDATA%` |
| 缓存在哪 | `~/Library/Caches` | `~/.cache` | `%LOCALAPPDATA%` |
| 负载怎么算 | Load Average | Load Average | 改用 CPU 使用率（系统没有 load，报告会注明） |

Windows 走系统自带的 PowerShell，不用额外装东西。它认的客户端目前是 WorkBuddy、Qoder、Trae、CodeBuddy、Codex、Claude、ChatGPT、ima 这几家，**没登记过的新产品**会按名字里的关键词自动扫进来，不会因为你装了个冷门的就什么都不报。

## 三、有三件事它不做，这才是重点

**第一，它不修故障。** 客户端报错、打不开、登录不上，那是故障排查，不是速度问题，找它没用。我不想让人以为装了个万能钥匙。

**第二，也是最要紧的：它不乱删你的东西。** 我写的时候给自己定了五条规矩，其中一条优先级最高——**动任何文件之前必须先问人，没点头一律不删。** 任何数据库文件、技能、项目、会话历史、配置和密钥，不是「确认后可以删」，而是根本不进清理范围。因为那个数据目录里混着账号态和你的历史，一把删掉等于重装，还得丢东西。

所以指望「一键腾出 20 G、速度翻倍」的人会失望：那 26.2 G 的大头它只给你报数，建议是**用客户端自己带的存储清理入口**，别手删。工具敢删的东西越少，你事后后悔的概率越低。

**第三，它不装成监控。** 数字是你机器**当下的快照**。我前后跑了几次，Load Average 从 10.15 到 3.89 都出现过——关掉几个窗口它就变了。这也是为什么我说它真能帮你提速：动作做完，你当场再跑一次，数字会自己降下来。

还有一点我得说在前面：这个 Skill 今天才发出来，装机量还是个位数——开头那张图上写着 0 次使用、0 人安装，你踩到的坑可能比我知道的多。Windows 和三平台上一些细节，欢迎直接在评论区拍我脸上。

最后给三条今天就能做的提速动作，不用装任何东西：

1. **同一时间只留一个 AI 客户端主用**，其余彻底退出（不是收进后台）。这是全部动作里提速最明显的一条，零风险。
2. **别把几十万文件的大目录当工作区。** 换成一个只放当前项目的目录，问一句等多久的情况会明显减少。
3. **卡的时候新开会话**，别在同一个长会话里硬撑。上下文越长越慢，这是物理规律。

你的 WorkBuddy 或者别的 AI 客户端，最近有没有明显变慢？你手上同时开着几个？评论区报个数，我挑几个典型帮你看看该从哪一步提速。

想接着一起聊 AI 的，可以来我的读者群：

> [点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

**科技不高冷，AI很好用。**

我是晚枫，关注我，带你一起玩AI！

### 参考链接

- [晚枫AI加速器 · SkillHub 页面：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-speed](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-speed)
- [晚枫AI加速器 · GitHub 源码目录：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-speed](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-speed)
- [晚枫 Skill 仓库根（含 20 多个开源 Skill）：https://github.com/CoderWanFeng/wanfeng-skills](https://github.com/CoderWanFeng/wanfeng-skills)
- [SkillHub 技能安装说明（提示词依据）：https://skillhub.cn/install/skillhub.md](https://skillhub.cn/install/skillhub.md)
- [晚枫 Skill 使用索引（各渠道入口汇总）：https://www.python4office.cn/wanfeng-skills/](https://www.python4office.cn/wanfeng-skills/)

## 相关阅读

- [微信占了4个G？让WorkBuddy帮你清理电脑空间](https://mp.weixin.qq.com/s?__biz=MzI2Nzg5MjgyNg==&mid=2247507385&idx=1&sn=317cf414cfcea054e5043456cc138141&chksm=eaf57c8cdd82f59a7e13d2014d6ffa1783d6561f60a4ced7cb1798fd1328b6f19f25d8ab64d5)
- [用Skill还要花Token？盘点5个常见AI问题](https://mp.weixin.qq.com/s/Y16J7vMUVBTqMyp4Rj3k1w)
- [学 AI 需要好电脑？就像说"聊天需要好手机"一样荒唐](https://mp.weixin.qq.com/s?__biz=MzUzNTc5NjA4NQ==&mid=2247505411&idx=1&sn=5acf3001593dabbc1270a31399b6bcf5&chksm=fa829619cdf51f0f45b9b88da147ddd0385c6984bcf16644b9716465f247f915d3d1243ca542)
- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/s/VoULSYCOVP_ftafJPLcGcQ)

*本文由[晚枫写作搭子skill：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner)写作，标题、配图、结构、排版均由它完成。*

