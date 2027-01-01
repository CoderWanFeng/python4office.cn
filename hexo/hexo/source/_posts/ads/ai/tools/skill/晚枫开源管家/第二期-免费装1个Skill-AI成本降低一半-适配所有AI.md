---
title: 给你的 AI 免费装1个技能，AI成本最少降低一半，适配所有平台
date: 2026-12-23 22:30:00
tags: [公众号文章, Skill, 晚枫开源管家, 开源, AI工具, 免费]
categories: AI工具评测
permalink: wanfeng-opensource-housekeeper-ep2-20261223/
cover: https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261230-osh-ep2-cover-v3.jpg
description: 晚枫开源管家第二期：不限于 WorkBuddy，WorkBuddy、Claude Code、Cursor、Codex、Cline 等支持 Skill 的 AI 工具都能装。MIT-0 开源免费，每次打开先问你想找哪方面的 AI 项目，去国内外 16 个开源平台找项目、用人话讲清、装好跑起来。附 4 种安装方式和一张「做 PPT 好看的技能」实测截图。
---
![晚枫开源管家第二期封面：免费装 1 个技能，AI 成本降低一半，支持 WorkBuddy、Claude、Cursor、Codex、Cline、Gemini、Qoder、TRAE 等 AI 工具](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261230-osh-ep2-cover-v3.jpg)

*图：晚枫开源管家第二期 · 适配所有 AI 工具 · 晚枫自制插图*

大家好，我是程序员晚枫。

**免费装 1 个 Skill，把 AI 的成本降低一半。**

先说清楚这句话的意思：不是说模型不要钱了，而是说——**大部分让你反复烧积分、烧 token 的活儿，本来不用让 AI 从零开始想。**

今天这篇是「晚枫开源管家」**第二期**。和上一期主要讲 WorkBuddy 不同，这一期讲清楚三件事：**它不限于 WorkBuddy，所有支持 Skill 的 AI 工具都能装；它本身 MIT-0 开源、完全免费；以及为什么先装它，能帮你把 AI 成本砍下来。**

赶时间的，先把入口放这：

**WorkBuddy 用户**：打开「专家·技能·连接器」→「技能」→ 搜「晚枫开源管家」→ 点「安装去试试」，就是下面这张图：

![在 WorkBuddy「专家·技能·连接器」里搜索晚枫开源管家](https://gcore.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-osh-ep2-wb-search.png)

*图：2026-12-23 在 WorkBuddy 搜索「晚枫开源管家」的本人客户端截图，点「安装去试试」就能直接装上用；页面显示 27 次使用、93 人安装，最新数字以 WorkBuddy 页面为准*

**其他 AI 工具用户**：Claude Code、Cursor、Codex、Cline、Gemini CLI、Qoder、Trae这些常见的 AI 工具都能装。把下面这句话发给你的 AI 就行。

```markdown
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_bf8c5b73/wanfeng-opensource-housekeeper。
```

装好之后怎么用？**调用「晚枫开源管家」这个技能，直接告诉它你想干什么就行**——不用背命令，也不用自己知道去哪个平台搜。

比如在 WorkBuddy 里选中「晚枫开源管家」，说一句「给我找一个制作 PPT 好看的技能」：

![在 WorkBuddy 里调用晚枫开源管家，直接说「给我找一个制作PPT好看的技能」](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261230-osh-ep2-wb-howto.png)

*图：2026-12-30 本人 WorkBuddy 客户端截图；调用「晚枫开源管家」把需求说清楚，它就去全平台找，再把候选讲成人话让你挑*

不止 PPT。想做文档、数据分析、做网站、优化自己的工作流……想做哪个方向，直接跟它说就行，比如：

- 「给我找一个做数据分析的技能，安装在本地」
- 「帮我找一个能做网站的 AI 项目，跑起来带我看看」
- 「我本地有个项目想发到 GitHub，帮我弄一下」

<!-- more -->

## 01 省 AI 成本的关键：别让 AI 从零想

不装这个技能，不管你在 WorkBuddy 里有多少积分，还是在别的 AI 工具里有多少额度，都不够用。

为什么？因为大多数人用 AI 的方式，是**从零开始硬聊**。

拿年底做 PPT 举例，我相信每个打工人都逃不掉。

**浪费成本的做法**：你把需求丢给 AI，它做一版，你不满意，改；再不满意，再改。来回沟通十几轮，最后做出来一个你仍然不满意的 PPT，积分或 token 已经花了一大堆。

**省成本的做法**：先给 AI 装一个「做 PPT 好看」的技能，再把你的内容直接丢给它，它给你一个好看、能用的 PPT。


| 做法              | 过程                               | 结果                         |
| ------------------- | ------------------------------------ | ------------------------------ |
| 从零硬聊          | 反复描述需求、改来改去             | 积分花一大堆，成品还不满意   |
| 先装 Skill 再干活 | 找到做好的技能，装好，把内容丢给它 | 少沟通几轮，直接出能用的结果 |

**这个方法的精髓就两个字：抄。**

说简单一点：在 AI 面前，我们要谦卑一点，承认自己就是个普通人。我们做过的工作，前人早就做过了，而且做得挺好——别人已经写好、验证过的 Skill 和开源项目，直接拿过来用就行了。

那么关键问题来了：**这些别人做好、拿来就能用的技能，去哪里找？**

答案是开源社区、开源项目。国外有 GitHub，国内有 AtomGit、Gitee。

可接下来又有个问题——不懂技术的朋友会说：这些平台我连账号都没有，也不知道去哪里找。

没关系，这件事交给「晚枫开源管家」。

## 02 晚枫开源管家：免费的「开源项目陪跑」Skill

「晚枫开源管家」（opensource-housekeeper）是晚枫工作室开源的一个纯对话式 Skill，版本 v2.1.0，MIT-0 协议，**完全免费**。

它做的事情，一句话：**给完全不懂技术的人做开源项目陪跑。**

### 每次打开，先问你一个问题

你把它打开，它的第一句话固定是：

> **今天想找哪方面的 AI 项目？**

然后给你 10 个方向：AI 编程、AI 画图 / 视频 / 音频、本地跑大模型、AI Agent / 工作流自动化、AI 办公 / 文档 / 表格、AI 搜索 / 知识库、AI 建站 / 前端 / 小工具、今日热门榜单、我自己有项目地址，或者「我要发布自己的项目 / 生成项目文档」。

你回一个数字就行，剩下的找、筛、讲、装、跑、改，它全包了。

### 它走的是这四条主线


| 主线             | 你得到什么                              | 关键动作                                                                                                                                                     |
| ------------------ | ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 找项目（默认）   | 国内外主流开源平台的项目候选            | 按方向去 GitHub、GitLab、Codeberg、Hugging Face、AtomGit、Gitee、GitCode、魔搭 ModelScope 等 16 个平台搜一遍，去重、筛选、标注来源，再用人话讲清每个是干嘛的 |
| 学用项目（主打） | 从「听说很厉害」到「我真的用起来了」    | 拉取 → 装依赖 → 跑起来 → 读懂目录结构 → 改一处验证 → 用你自己的真实任务跑一遍                                                                           |
| 发布项目         | 把本地项目推到 GitHub / AtomGit / Gitee | 先问账号和仓库情况，再选 SSH 或 PAT，初始化仓库、写 README、绑定远程、push；代码、文档、图片集、笔记都算                                                     |
| 生成文档         | 一份结构化的项目知识库                  | 复用「晚枫知识库」Skill，把项目整理成仓库 Wiki 文档                                                                                                          |

它有两个我特别喜欢的小设计：

- **「找」看全平台，「发」看三家。** 找项目时国内外 16 个平台都要覆盖，一个都不许默默漏掉；发布时才聚焦 GitHub / AtomGit / Gitee 三家。
- **报错按 5 段式讲人话。** 原文 + 人话 + 根因 + 3 步 + 兜底，不会把一屏红字原样甩回给你。常见术语也有大白话解释：仓库、提交、分支、远程、SSH Key、PAT、.gitignore。

![晚枫开源管家工作流程：找项目、讲人话、跑起来、改一处](https://gcore.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-osh-ep2-flow.jpg)

*图：晚枫开源管家的主线流程 · 晚枫自制插图，步骤来自 v2.1.0 的 SKILL.md*

## 03 不限于 WorkBuddy：4 种装法，适配所有 AI

上一期我主要讲的是在 WorkBuddy 里怎么用。但「晚枫开源管家」不是 WorkBuddy 专属的：它就是一份 `SKILL.md` 加 7 份参考文档，没有绑定任何平台的专属接口。

**只要你的 AI 工具支持加载 Skill 或自定义指令，就能装。** 能联网、能执行命令的工具，还能真的帮你拉项目、装依赖、跑起来；权限不够的工具，至少能帮你找项目、筛项目、把项目讲明白。


| 你在用                                                                    | 怎么装                                                                                          | 适合谁                                   |
| --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| WorkBuddy                                                                 | 「专家·技能·连接器」→「技能」→ 搜「晚枫开源管家」→ 安装去试试；或走文末分享页              | 不想碰命令行的人                         |
| 支持 skills CLI 的工具（Claude Code、Cursor、Codex、Cline 等 20+ 客户端） | 终端执行 `npx skills add CoderWanFeng/wanfeng-skills --skill opensource-housekeeper`            | 习惯在终端装东西的人                     |
| 任意支持 Skill 安装的 AI 工具                                             | 把 SkillHub 的安装提示词发给它                                                                  | 不想自己找目录的人                       |
| 手动加载                                                                  | 从 GitHub / AtomGit 下载 `skills/opensource-housekeeper/` 整个目录，交给你的工具加载 `SKILL.md` | 想改源码、或国内网络访问 GitHub 不稳的人 |

手动加载时，GitHub 打不开就用 AtomGit 镜像，两个仓库的内容和路径是一样的。

**WorkBuddy 用户**，可以直接打开这个分享页，按页面提示查看、添加或使用：

> [晚枫开源管家 · WorkBuddy 技能页：https://www.workbuddy.cn/share/asset?shareCode=VzFsbMIdXah8FqxDwGh7sC&sig=KFPsw8U_-RWvzi-r](https://www.workbuddy.cn/share/asset?shareCode=VzFsbMIdXah8FqxDwGh7sC&sig=KFPsw8U_-RWvzi-r)

**其他 AI 工具用户**，把这句复制给你的 AI：

```markdown
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_bf8c5b73/wanfeng-opensource-housekeeper。
```

想看源码、手动加载的，入口在这：

> [晚枫开源管家 · GitHub 源码：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/opensource-housekeeper](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/opensource-housekeeper)

> [晚枫开源管家 · AtomGit 国内镜像：https://atomgit.com/CoderWanFeng1/wanfeng-skills/tree/main/skills/opensource-housekeeper](https://atomgit.com/CoderWanFeng1/wanfeng-skills/tree/main/skills/opensource-housekeeper)

> [晚枫开源管家 · SkillHub 发布页：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-opensource-housekeeper](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-opensource-housekeeper)

我的 Skill 入口都汇总在这个索引页，后面再上新的也会加进去：

> [晚枫 Skill 使用索引（WorkBuddy / SkillHub / GitHub 入口汇总）：https://www.python4office.cn/wanfeng-skills/](https://www.python4office.cn/wanfeng-skills/)

装好后，直接告诉它你想干嘛就行，比如「给我找一个做 PPT 好看的技能，安装在本地」。

**版本说明**：GitHub 仓库里的 `SKILL.md` 当前是 v2.1.0，SkillHub 等渠道的展示版本可能有同步延迟，具体以你安装时页面显示为准。

## 04 免费装 1 个 Skill，成本为什么能降一半

先把「免费」说清楚：Skill 本身是 MIT-0 开源协议，**不卖订阅、不卖解锁、没有付费 API**。它不会向你额外收一分钱，也不要求你为它配置任何 API Key——你额外付出的，只是你的 AI 工具本来就要消耗的模型调用或积分。

那「成本降低一半」省在哪？说白了，省在三处：

![免费装 1 个 Skill，成本省在哪 3 处](https://gcore.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-osh-ep2-checklist.jpg)

*图：晚枫开源管家的三个省钱点 · 晚枫自制插图，「成本降低一半」是方向不是账单*

**第一，省「买技能」的钱。** 别人做好、拿来就能用的技能，很多已经在开源社区里了。你用开源管家把它们找出来，免费装到本地，不用再去买打包好的付费技能。

**第二，省「从零试错」的钱。** 以前是让 AI 一遍遍猜你想要什么；现在是它先去全平台搜一圈，把现有的、别人验证过的方案找出来，讲清每个适合谁，再让你挑一个装。**一次找对，比拼十次提示词便宜。**

**第三，省「反复返工」的钱。** 报错有人话翻译，每一步命令先讲原理再执行，跑通之后还带你改一处、用真实任务验证。少卡一轮，就少烧一轮 token 和积分。

所以我说的「AI 成本降低一半」，是一个方向，不是对所有人的精确承诺：**你原来在多少件事上跟 AI 反复磨，就能省掉多少；用得越频繁，省得越明显。**

具体能省多少，还要看你的 AI 工具怎么计费、你选择装哪些开源项目，**以各平台实际账单为准**。

## 05 实测一遍：从「想做个好看的 PPT」开始

口播视频里我演示的就是这一步。

**第一步**，打开 WorkBuddy，在「专家·技能·连接器」里点「技能」，输入「晚枫开源管家」，点「安装去试试」（截图在文章开头）。

**第二步**，装好之后直接跟它说：

```markdown
给我找一个制作 PPT 好看的技能，安装在本地。
```

**第三步**，它去国内外开源平台搜罗，去重筛好，把候选讲成人话给你挑。截图里这次实测，它去了 GitHub、GitLab、Codeberg、Gitee 码云、AtomGit、GitCode、魔搭 ModelScope 等平台，用时 1 分 22 秒，给出了 3 个候选：


| 候选                      | 来源                             | 一句话                                                                                                |
| --------------------------- | ---------------------------------- | ------------------------------------------------------------------------------------------------------- |
| open-kimi-ppt-skill       | GitHub                           | 一行命令装好，让 AI 按 30 套视觉主题做 PPT，逐页导出图片做「视觉体检」后再生成 `.pptx`                |
| @bytedance/ppt-generation | 魔搭 ModelScope（字节官方，MIT） | 逐页用 AI 生图，支持商务、学术、极简、Keynote、创意五种调性；缺点是每页是整张图，改字要重生           |
| ppt-master                | GitHub 86.3k Star（MIT）         | 把 PDF / DOCX / 主题变成原生可编辑的 PowerPoint，形状、图表、母版、动画都在；缺点是技能包重，要装依赖 |

![晚枫开源管家在 WorkBuddy 里给出的 3 个 PPT 技能候选](https://gcore.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-osh-ep2-wb-result.png)

*图：2026-12-23 本人 WorkBuddy 客户端实测截图；它会列出每个候选的来源、一句话说明、适合谁和缺点，具体结果以实际搜索为准*

你看，**它不光会找，还会主动告诉你每个候选的缺点**：哪个要装依赖、哪个改字要重生、哪个包重。这也是我觉得它值钱的地方——不是把一堆链接甩给你，而是让你在装之前就知道自己会得到什么。

选好之后，它就会帮你把对应的技能装到本地。除了做 PPT，做文档、做数据分析、做自己的网站、优化自己的工作流程，都可以先让它去找一个对应的技能或开源项目。

## 06 先把边界摊开说：它做不到的事

夸了这么多，它做不到的事我也先把边界摊开说：

1. **它是纯对话式 Skill，不是独立软件。** 能不能真的下载、装依赖、启动，取决于你用的 AI 工具有没有终端、网络和文件权限；没有这些权限，它只能「说」不能「做」。
2. **开源不等于零成本。** 开源项目本身免费，但有些项目要调模型 API、要 Key、要付费服务或特定硬件；这些它会在动手前先讲清楚，是否继续由你决定，**以项目页面和官方说明为准**。
3. **不保证每个项目都能一次跑通。** 上游停更、网络被挡、本机环境不兼容，都可能卡住；它会按 5 段式给你人话兜底，但做不到「包成功」。
4. **公开前要你自己把关。** 推送到公开仓库前它会提醒你检查凭证和敏感文件，但资料该不该公开，最终由你判断。
5. **「成本降低一半」是方向不是账单。** 你的 AI 工具的积分或模型费用照常按它的规则计算，**以实际账单为准**。

它想省掉的是「听不懂暗号」和「从零试错」这两步，不是绕过真实条件和真实成本。

## 最后

这一期最想跟你说的一句话，就是口播里的那句：

**在 AI 面前，我们要谦卑一点。我们做过的工作，前人早就做过了，而且已经做得很好，直接拿过来用就行了。**

「晚枫开源管家」只是帮你把「找、讲、装、跑、改」这几步串起来的一个免费 Skill。它不挑平台：WorkBuddy 能装，Claude Code、Cursor、Codex、Cline 这些支持 Skill 的 AI 工具也能装。

**免费装 1 个 Skill，先把 AI 的成本降下来。**

💬 **来评论区聊聊**：你第一个想做的工作是什么？你第一个想「抄」的别人的工作经验是什么？我挑几个，下期直接用开源管家带大家走一遍。

想一起练 AI、交流实战中遇到的问题，可以来我的微信学习群：

> [点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

**科技不高冷，AI很好用。**
我是晚枫，关注我，带你一起玩AI！

### 参考链接

- [晚枫开源管家 · GitHub 源码：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/opensource-housekeeper](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/opensource-housekeeper)
- [晚枫开源管家 · AtomGit 国内镜像：https://atomgit.com/CoderWanFeng1/wanfeng-skills/tree/main/skills/opensource-housekeeper](https://atomgit.com/CoderWanFeng1/wanfeng-skills/tree/main/skills/opensource-housekeeper)
- [晚枫开源管家 · SkillHub 发布页：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-opensource-housekeeper](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-opensource-housekeeper)
- [晚枫开源管家 · WorkBuddy 技能页：https://www.workbuddy.cn/share/asset?shareCode=VzFsbMIdXah8FqxDwGh7sC&sig=KFPsw8U_-RWvzi-r](https://www.workbuddy.cn/share/asset?shareCode=VzFsbMIdXah8FqxDwGh7sC&sig=KFPsw8U_-RWvzi-r)
- [wanfeng-skills 仓库首页（全部 Skill）：https://github.com/CoderWanFeng/wanfeng-skills](https://github.com/CoderWanFeng/wanfeng-skills)
- [晚枫 Skill 使用索引：https://www.python4office.cn/wanfeng-skills/](https://www.python4office.cn/wanfeng-skills/)
- [SkillHub 安装指南：https://skillhub.cn/install/skillhub.md](https://skillhub.cn/install/skillhub.md)

## 相关阅读

- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/s/VoULSYCOVP_ftafJPLcGcQ)
- [用 WorkBuddy 积分免费生成数字人：「晚枫数字人 Skill」发布新版本](https://mp.weixin.qq.com/s/SiIpxiOLsbz1I8gR6cPOFg)
- [晚枫自动剪视频Pro开源了，还有另外3个视频Skill，直接拿去用！](https://mp.weixin.qq.com/s/jBrraXZFLcX-Cggc-CPbgA)
- [用Skill还要花Token？盘点5个常见AI问题](https://mp.weixin.qq.com/s/Y16J7vMUVBTqMyp4Rj3k1w)

---

*本文由[晚枫写作搭子skill：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner)写作，标题、配图、结构、排版均由它完成。*

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
