---
title: 晚枫 Skill 使用索引
date: 2026-12-21 12:00:00
tags: [Skill, 使用索引, WorkBuddy, SkillHub]
categories: [AI工具评测]
description: 晚枫工作室已公开发布的 Skill 使用索引：按项目列出能做什么、怎么开始、当前版本，以及在 WorkBuddy 开放平台、SkillHub、GitHub 的开源入口和相关文章。固定地址：https://www.python4office.cn/wanfeng-skills/。
permalink: wanfeng-skills/
---

# 晚枫 Skill 使用索引

> 固定地址：[https://www.python4office.cn/wanfeng-skills/](https://www.python4office.cn/wanfeng-skills/)
> 最后更新：2026-12-31

这里汇总晚枫工作室已公开发布的 23 个开源 Skill 和 1 个 WorkBuddy 团队「晚枫自媒体搭子」。每个项目都写清楚：**能做什么、怎么开始、在哪里用、当前版本、相关文章**。

**入口按渠道分开标注**：WorkBuddy 开放平台、SkillHub 安装、GitHub 开源源码；WorkBuddy 团队单独标注。没有上架或未核实的渠道不放入口。

> 说明：不是所有 Skill 都在每个渠道上架，也不代表所有 Skill 或生成过程都免费。模型调用、视频生成、配音、积分、外部 API 等是否收费、需要什么权限或依赖，以对应平台页面和项目 `README.md` / `SKILL.md` 为准。

## 三种通用使用路线

### 1. WorkBuddy 开放平台

打开对应项目的 WorkBuddy 分享 / 技能页，按页面提示查看、添加或使用。分享链接里的 `shareCode`、`sig` 参数请原样保留。

「晚枫自媒体搭子」是 WorkBuddy 团队资产（8 个 AI 角色协作），不是跨平台的 Skill 安装包，单独列在下方。

### 2. SkillHub 安装

打开对应项目的 SkillHub 页面，复制页面提供的安装提示词，交给支持 Skill 安装的 AI 工具。已核实的提示词示例：

```markdown
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_bf8c5b73/wanfeng-digital-human。
```

其他项目请以各自 SkillHub 页面显示的提示词为准。

### 3. GitHub 开源源码

打开对应项目的 GitHub 目录，按目录里的 `README.md` 或 `SKILL.md` 安装、配置。开源项目都在仓库 `CoderWanFeng/wanfeng-skills` 的 `skills/<项目目录>` 下；部分项目需要本地环境（如 Python、ffmpeg）或调用第三方服务，按项目文档准备。

## 项目总览

| 项目 | 能做什么 | 可用渠道 | 版本 |
| --- | --- | --- | --- |
| 晚枫数字人 | 照片、文稿或录音生成数字人口播视频，长片可选 4K/HDR | WorkBuddy · SkillHub · GitHub | 2.3.2 |
| 晚枫数字人-Pro | 长口播数字人生产线（已归档，日常用普通版） | GitHub | 4.1.1（归档） |
| 晚枫自媒体搭子 | WorkBuddy 团队：8 个 AI 角色协作，一稿多发 | WorkBuddy 团队入口 | 1.2.2 |
| 晚枫自动剪视频-Pro | 口播 / 文稿生成的数字人混剪与封面（完整维护版） | WorkBuddy · GitHub | 1.11.1 |
| 晚枫自动剪视频 | 口播视频自动弹动效卡（开源体验版，不能生成数字人） | SkillHub · GitHub | 1.3.5 |
| 晚枫自动剪vlog | 随手拍素材先行的日常 vlog 剪辑 | GitHub | 1.0.1 |
| 晚枫AI动画 | 一句话 / 任意素材生成竖版 MG 视频或横版长视频 | SkillHub · GitHub | 2.4.1 |
| 晚枫AI带货视频 | 商品链接 / 商品图 / 卖点生成不出镜带货短片 | GitHub | 1.1.2 |
| 晚枫模特换装 | 模特图 + 服装图生成换装走秀短片 | SkillHub · GitHub | 1.1.1 |
| 知识短视频 | 口播稿到成片一条命令生成知识类短视频 | SkillHub · GitHub | 2.2.1 |
| 晚枫写作搭子 | 从选题、起标题、配图到排版预览的长文写作全流程 | WorkBuddy · GitHub | 1.8.1 |
| 封面侠 | 一篇文章一次生成多平台封面与正文配图 | SkillHub · GitHub · 在线体验（腾讯 QClaw） | 5.4.1 |
| 晚枫爆款数据分析 | 多平台账号数据归因与月度运营报告 | SkillHub · GitHub | 1.3.1 |
| 选题雷达 | 全网热搜收集、关键词过滤与热度打分 | SkillHub · GitHub | 1.0.1 |
| AI热点选题 | 从 AIHOT 热点数据里每天自动选一条题 | SkillHub · GitHub | 1.0.1 |
| 公众号保存侠 | 不登录把公众号文章保存为单个 MHTML 文件 | SkillHub · GitHub | 2.0.1 |
| 晚枫速读侠 | 多格式文档转 Markdown 并生成摘要 | SkillHub · GitHub | 1.0.3 |
| 晚枫知识库 | 为任意项目生成仓库 Wiki 知识库 | SkillHub · GitHub | 1.0.3 |
| 晚枫个人网站 | 对话式生成并部署个人网站（5 种类型） | SkillHub · GitHub | 2.3.1 |
| 晚枫开源管家 | 零基础拉取、读懂、运行和发布开源项目 | WorkBuddy · SkillHub · GitHub | 2.1.1 |
| 晚枫AI加速器 | 解决 AI 越用越慢：五层取证查原因，按优先级给提速动作 | WorkBuddy 开放平台 · 技能页可搜 · SkillHub · GitHub | 1.0.0 |
| 晚枫免费AI选择器 | 两问挑出能直接上手的免费 AI | WorkBuddy · SkillHub · GitHub | 1.3.2 |
| 免费大模型查找器 | 3 轮对话查出当前能免费使用的大模型 | SkillHub · GitHub | 1.0.1 |
| WorkBuddy积分 | WorkBuddy 每日积分签到、猫猫旅行与盲盒 | SkillHub · GitHub | 1.0.1 |

## 视频与数字人

### 晚枫数字人

- **能做什么**：数字人口播视频。路线一：用软件/WorkBuddy 积分生成 4–10 秒短片；路线二：用文稿或自己的录音驱动口型生成长视频，画面后端可选 MiniMax H3 或千问 HappyWan（支持 4K/HDR），按平台报价计费。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 开放平台：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=IGTPKJPACSm6mEPuWOkRjN&sig=6WkK2mrNhyQAEksY)
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-digital-human)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human)
  - 注意：路线一 4–10 秒短片可用 WorkBuddy 积分；路线二会调用 MiniMax H3 / HappyWan 等后端，是否收费、额度和密钥要求以项目 README 与对应平台页面为准，生成前先看报价。两条路线都会先体检素材再开工。
- **相关文章**：
  - [1.1万次下载，晚枫数字人接上阿里HappyWan，4K也能做了](https://www.python4office.cn/wanfeng-digital-human-happywan-20261220/)
  - [「晚枫数字人」开源了，下载 5000 多次后加了长视频路线](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA/20261129-%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA%E5%BC%80%E6%BA%90%E4%BA%86-%E4%B8%8B%E8%BD%BD4800%E6%AC%A1%E5%90%8E%E5%8A%A0%E4%BA%86%E9%95%BF%E8%A7%86%E9%A2%91%E8%B7%AF%E7%BA%BF/)
  - [下载 5000 多次，晚枫数字人我开源了，还加了长视频路线](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA/20261129-%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA%E5%BC%80%E6%BA%90%E4%BA%86-%E4%B8%8B%E8%BD%BD5000%E5%A4%9A%E6%AC%A1%E5%90%8E%E5%8A%A0%E4%BA%86%E9%95%BF%E8%A7%86%E9%A2%91%E8%B7%AF%E7%BA%BF/)
  - [免费数字人 Skill 下载量破 4000：发一张照片，让它替你说话](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA/20261125-%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BAskill%E4%B8%8B%E8%BD%BD%E9%87%8F%E7%A0%B44000-%E5%8F%91%E4%B8%80%E5%BC%A0%E7%85%A7%E7%89%87%E8%AE%A9%E5%AE%83%E6%9B%BF%E4%BD%A0%E8%AF%B4%E8%AF%9D/)
  - [「晚枫数字人 Skill」发布新版本：用 WorkBuddy 积分免费生成数字人](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA/20261111-%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BAskill%E6%96%B0%E7%89%88%E6%9C%AC-%E7%94%A8workbuddy%E7%A7%AF%E5%88%86%E5%85%8D%E8%B4%B9%E7%94%9F%E6%88%90%E6%95%B0%E5%AD%97%E4%BA%BA/)
  - [我做了个「晚枫数字人」Skill：不会剪辑，也能做自己的数字人视频](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA/20261110-%E6%88%91%E5%81%9A%E4%BA%86%E4%B8%AA%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BAskill-%E4%B8%8D%E4%BC%9A%E5%89%AA%E8%BE%91%E4%B9%9F%E8%83%BD%E5%81%9A%E8%87%AA%E5%B7%B1%E7%9A%84%E5%8F%A3%E6%92%AD%E8%A7%86%E9%A2%91/)
  - [我做了个「晚枫数字人」Skill：不会剪辑，也能做自己的口播视频](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA/20261110-%E6%88%91%E5%81%9A%E4%BA%86%E4%B8%AA%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BAskill-%E4%B8%8D%E4%BC%9A%E5%89%AA%E8%BE%91%E4%B9%9F%E8%83%BD%E5%81%9A%E8%87%AA%E5%B7%B1%E7%9A%84%E5%8F%A3%E6%92%AD%E8%A7%86%E9%A2%91-%E5%85%AC%E4%BC%97%E5%8F%B7%E7%89%88/)

### 晚枫数字人-Pro

- **能做什么**：面向长口播的数字人生产线，一次可对接可灵、Vidu、HeyGen、D-ID、百炼万相、火山、MiniMax、ComfyUI 自托管等多家平台；本地先体检素材与报价，再调用各平台 API 出片。
- **怎么开始 / 在哪里用**：
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-digital-human-pro)
  - 注意：已停止更新（归档维护，末版 v4.1.1），日常做数字人请用「晚枫数字人」。项目已开源、不单独售卖，请以 GitHub 源码和 README 为准；其中多家第三方平台通常需要各自账号 / API 密钥，并按平台规则计费。
- **相关文章**：
  - [3000 次下载后，我发了数字人 Pro：67 秒口播，出镜只花 3.9 元](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BA-Pro/20261119-%E6%99%9A%E6%9E%AB%E6%95%B0%E5%AD%97%E4%BA%BAPro-skill-%E4%B8%8B%E8%BD%BD3000%E6%AC%A1%E5%90%8E%E6%88%91%E5%81%9A%E4%BA%86%E9%95%BF%E5%8F%A3%E6%92%AD%E7%94%9F%E4%BA%A7%E7%BA%BF/)

### 晚枫自媒体搭子

- **能做什么**：WorkBuddy 团队资产：给一个选题或方向，团队内 8 个 AI 角色分工，产出短视频（竖版 / 横版、真人口播或数字人出镜）、小红书图文、公众号小绿书、公众号长文，以及微博 / 朋友圈 / 社群短文案，各带封面与发布文案。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 团队入口：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=Jx6m1o2CkzFqMi4fSjQT0I&sig=-XREOG94SmJJU1HF)
  - 注意：这是 WorkBuddy 团队，不是 SkillHub / GitHub 上的单个 Skill，目前没有 SkillHub 或 GitHub 开源入口。分享页购买标注为 199 元、版本 v1.2.2，价格与权益以页面为准；模型、配音、数字人等调用是否额外计费需分别确认。
- **相关文章**：
  - [8 个 AI 分工干活，WorkBuddy 帮我一稿多发](https://www.python4office.cn/wanfeng-content-team-workbuddy-20261221/)

### 晚枫自动剪视频-Pro

- **能做什么**：真人口播或文稿生成数字人的完整混剪与封面生产线。开场先单选「我自己提供口播」或「用数字人生成口播」，两条线都做语义 A/B 预分镜；逐帧自绘、整屏排版、圆形人头、步骤条、一段话配一个画面、按语速配画面、说什么就出什么效果；宽屏可选、品牌 logo 自动去官网抓取、字幕里品牌名写错先列出来问你改不改、响度归一、封面换字换 logo。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 开放平台：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/mograph-pro)
  - 注意：完整维护版 mograph-pro 已按 MIT-0 开源，可直接从 GitHub 目录安装或自行打包；如通过 WorkBuddy 页面使用，费用与权益以页面当前说明为准。本地使用可能需要按 README 准备 ffmpeg 等环境。
- **补充说明**：
  - 素材不够、或自绘动画会超过全片 50% 时，会从 Pexels 找主题相关的免费可商用素材补足，把自绘动画控制在 50% 以内。
  - 成片开头前几秒优先用实拍把开场那句话演出来：用户给了对得上的素材就用用户的，没有就去 Pexels 找主题匹配的实拍视频，实在没有再回自绘。
  - 29 项检查贯穿全片；成片左下角常驻制作署名。
  - 日常随手拍碎片 vlog 不在这条线里，用姊妹技能「晚枫自动剪vlog」。
- **相关文章**：
  - [用 Skill 还要花 Token？盘点 5 个常见 AI 问题](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/261216-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98-%E7%A7%AF%E5%88%86%E8%80%97%E6%97%B6%E6%B5%81%E9%87%8F%E4%B8%80%E6%AC%A1%E8%AF%B4%E6%B8%85/)
  - [一条口播丢给 WorkBuddy，视频号抖音都破了 10 万](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/261215-%E4%B8%80%E6%9D%A1%E5%8F%A3%E6%92%AD%E4%B8%A2%E7%BB%99WorkBuddy-%E8%A7%86%E9%A2%91%E5%8F%B7%E6%8A%96%E9%9F%B3%E9%83%BD%E7%A0%B4%E4%BA%8610%E4%B8%87/)
  - [9 块钱的 AI 剪辑 Skill，剪出 11 万播放还赚回 40 元](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/261204-9%E5%9D%97%E9%92%B1%E7%9A%84AI%E5%89%AA%E8%BE%91Skill-%E5%89%AA%E5%87%BA11%E4%B8%87%E6%92%AD%E6%94%BE%E8%BF%98%E8%B5%9A%E5%9B%9E40%E5%85%83/)
  - [晚枫自动剪视频 Pro 开源了，还有另外 3 个视频 Skill](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/20261127-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91Pro%E5%BC%80%E6%BA%90%E4%BA%86-%E8%BF%98%E6%9C%893%E4%B8%AA%E8%A7%86%E9%A2%91Skill/)
  - [1 条口播出 4 份成品：晚枫自动剪视频 Pro 新版本（改写版）](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/20261125-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91Pro-1%E6%9D%A1%E5%8F%A3%E6%92%AD%E5%87%BA4%E4%BB%BD-%E6%94%B9%E5%86%99%E7%89%88/)
  - [1 条口播出 4 份成品：晚枫自动剪视频 Pro 新版本](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/20261125-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91Pro-1%E6%9D%A1%E5%8F%A3%E6%92%AD%E5%87%BA4%E4%BB%BD/)
  - [跑通了！我的 AI 自动剪视频 Skill 可以接单了](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/20261121-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91skill%E5%AE%9E%E6%88%98-%E5%8F%91%E5%B8%831%E5%A4%A9%E6%92%AD%E6%94%BE1.7%E4%B8%87%E6%94%B6%E8%97%8F202/)
  - [这才是真正的 AI 剪辑：嘴上说什么，画面就自动出什么](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/20261120-%E8%BF%99%E6%89%8D%E6%98%AF%E7%9C%9F%E6%AD%A3%E7%9A%84AI%E5%89%AA%E8%BE%91-%E8%AF%B4%E4%BB%80%E4%B9%88%E5%87%BA%E4%BB%80%E4%B9%88/)
  - [剪口播的 10 步，我做成了付费 Skill：184 秒剪到 81 秒](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91-Pro/20261119-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91Pro-184%E7%A7%92%E5%8F%A3%E6%92%AD%E5%89%AA%E5%88%B081%E7%A7%92%E6%88%90%E7%89%87/)

### 晚枫自动剪视频

- **能做什么**：晚枫自动剪视频开源体验版（免费）：只给真人口播视频按讲话内容卡点加字卡、数据卡、图表、对比框、清单、引用卡并渲染成片。**不能生成数字人**；横版成片、小绿书 / 小红书贴图、发布文案、完整动画流水线都在「晚枫自动剪视频-Pro（已开源）」里。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-mograph)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/mograph)
  - 注意：基础版已开源（MIT-0）；完整维护版见「晚枫自动剪视频-Pro」。本地渲染环境与依赖以项目 README 为准。
- **补充说明**：
  - 运行时先给 3 条真片示例（1 条普通版 + 2 条 Pro 版早期成片）讲清差别，再按体验版继续剪，不升级也完全能用。
  - 内置两条路径：通用路径适合所有口播（普通用户默认走这条），「晚枫专用」路径是工作室自有打法，属于隐藏彩蛋。
  - 第一步先问素材来源：没有口播视频、或不懂什么是口播视频时，直接用内置默认口播稿顶上，不现写稿。
- **相关文章**：
  - [我做了个「晚枫自动剪视频」Skill：口播视频，讲话到哪卡弹到哪](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%A7%86%E9%A2%91/20261116-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AA%E8%BE%91skill-%E5%8F%A3%E6%92%AD%E8%A7%86%E9%A2%91%E8%87%AA%E5%8A%A8%E5%BC%B9%E5%8A%A8%E6%95%88%E5%8D%A1/)

### 晚枫自动剪vlog

- **能做什么**：把随手拍的视频、照片目录交给 AI：先看镜头、选叙事形式、写第一人称旁白、排转场与动效，先出样片再出成片，不需要口播稿或字幕。
- **怎么开始 / 在哪里用**：
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/mograph-vlog)
  - 注意：目前只提供 GitHub 开源源码；本地环境与依赖以项目 README 为准。
- **相关文章**：
  - [24 段随手拍丢进一个目录，AI 自己剪出 46 秒 vlog](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AAvlog/261205-%E6%99%9A%E6%9E%AB%E8%87%AA%E5%8A%A8%E5%89%AAvlog-24%E6%AE%B5%E9%9A%8F%E6%89%8B%E6%8B%8DAI%E5%89%AA%E5%87%BA46%E7%A7%92%E6%88%90%E7%89%87/)

### 晚枫AI动画

- **能做什么**：分两类片子。分类 1（默认）：任意素材（描述、文档、截图、数据）生成 24–25 秒竖版 MG 短视频，8 种内置风格 + 自定义，6 种画幅（9:16 / 2:3 / 4:5 / 1:1 / 16:9 / 4:3），三档配音（静音 / 系统电子音 / 本地克隆音色），全程本地零付费。分类 2：已有的口播 / 录屏 + 字幕生成 3–15 分钟 16:9 横版长片，画面全自绘、只借原声。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-style-video)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/ai-style-video)
  - 注意：视频混流等步骤依赖本地 ffmpeg 等环境；配音可选本地模型或系统音色，依赖与费用以项目 README 为准。
- **相关文章**：
  - [我做了个「晚枫AI动画」Skill：8 种视频风格，任意素材竖屏 MG 视频](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%ABAI%E5%8A%A8%E7%94%BB/20261116-%E6%99%9A%E6%9E%ABAI%E5%8A%A8%E7%94%BBskill%E4%B8%8A%E7%BA%BFSkillHub-8%E7%A7%8D%E9%A3%8E%E6%A0%BC%E4%BB%BB%E6%84%8F%E7%B4%A0%E6%9D%90%E7%AB%96%E5%B1%8FMG%E8%A7%86%E9%A2%91/)

### 晚枫AI带货视频

- **能做什么**：给商品链接、商品图或一段卖点文字，生成 9:16 竖屏约 24–25 秒、不出镜的带货短片，含配音、商品信息卡、合规检查与封面发布包；不接药品、医疗器械、保健食品、医美、金融、法律等类目。
- **怎么开始 / 在哪里用**：
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-sales-video)
  - 注意：目前只提供 GitHub 开源源码；按项目说明全流程本地渲染、不调用付费接口，但需要按 README 准备本地渲染环境；不虚构价格、优惠、销量与评价。
- **相关文章**：
  - [25 秒一条带货视频，不请人不出镜，我把它开源了](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%ABAI%E5%B8%A6%E8%B4%A7%E8%A7%86%E9%A2%91/261203-25%E7%A7%92%E4%B8%80%E6%9D%A1%E5%B8%A6%E8%B4%A7%E8%A7%86%E9%A2%91-%E4%B8%8D%E8%AF%B7%E4%BA%BA%E4%B8%8D%E5%87%BA%E9%95%9C-%E6%88%91%E6%8A%8A%E5%AE%83%E5%BC%80%E6%BA%90%E4%BA%86/)

### 晚枫模特换装

- **能做什么**：模特图 + 服装图，分步确认参数，自动换装、生成卡点音乐并合成 9:16 短片，支持一套模特 × 多套服装批量生产，出片后逐帧质检。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-model)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-model)
  - 注意：模型 / 图像 / 视频生成能力是否收费、需要什么账号或密钥，以项目 README 与所用平台页面为准。
- **相关文章**：
  - [30 秒教会你用晚枫模特换装 Skill，零门槛免费出换装视频](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%A8%A1%E7%89%B9%E6%8D%A2%E8%A3%85/20261123-30%E7%A7%92%E6%95%99%E4%BC%9A-%E6%99%9A%E6%9E%AB%E6%A8%A1%E7%89%B9%E6%8D%A2%E8%A3%85skill%E9%9B%B6%E9%97%A8%E6%A7%9B%E5%85%8D%E8%B4%B9/)
  - [我做了个 AI 模特换装 Skill，把衣服丢进去，就能看到上身效果](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E6%A8%A1%E7%89%B9%E6%8D%A2%E8%A3%85/20261123-%E6%88%91%E5%81%9A%E4%BA%86%E4%B8%AA%E6%99%9A%E6%9E%AB%E6%A8%A1%E7%89%B9%E6%8D%A2%E8%A3%85skill-5%E5%A5%97%E8%A1%A3%E6%9C%8D%E4%B8%80%E6%9D%A1%E7%89%87%E6%A8%A1%E7%89%B9%E8%87%AA%E5%B7%B1%E8%B5%B0/)

### 知识短视频

- **能做什么**：知识类短视频全流程：口播稿 → 视觉 → 动画 → TTS → 渲染。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-knowledge-short-video)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/knowledge-short-video)
  - 注意：TTS、动画渲染等可能需要本地环境或第三方服务，依赖与费用以项目 README 为准。
- **相关文章**：
  - [我做了个「知识短视频」Skill：口播稿到成片，一条命令](https://www.python4office.cn/ads/ai/tools/%E7%9F%A5%E8%AF%86%E7%9F%AD%E8%A7%86%E9%A2%91/20261116-%E7%9F%A5%E8%AF%86%E7%9F%AD%E8%A7%86%E9%A2%91skill-%E5%8F%A3%E6%92%AD%E7%A8%BF%E5%88%B0%E6%88%90%E7%89%87%E4%B8%80%E6%9D%A1%E5%91%BD%E4%BB%A4/)

## 写作与内容运营

### 晚枫写作搭子

- **能做什么**：把 AI 热点、产品体验或官方资料整理成可直接发布的中文长文，9 步全流程：事实核验 → 按类型搭结构 → 利益前置标题 → 主动亮短板 → 配图（默认代码生图 + 网页截图）→ 素材归档（一篇文章一个子目录，正文配图不需要图床）→ 链接位置格式 → 发布前检查 → 本地排版预览页点「复制到公众号」带排版粘贴，最后必问要不要生成 2350×1000 文章封面（放文章开头，有图床用直链、没有用本地）。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 开放平台：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=4NTuau43u1aF4GQTkzms1A&sig=jWCAPdsStcCsro_k)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner)
  - 注意：配图、排版预览等脚本需要本地 Python 环境，具体步骤见项目 SKILL.md；本项未提供 SkillHub 页面，请走 WorkBuddy 或 GitHub。不上传后台草稿、不调用公众号接口。
- **相关文章**：
  - [人在日本，视频 Skill 被夸破千，写作搭子又更新一版](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E5%86%99%E4%BD%9C%E6%90%AD%E5%AD%90/261213-%E5%86%99%E4%BD%9C%E6%90%AD%E5%AD%90skill-%E9%BB%98%E8%AE%A4%E9%85%8D%E5%9B%BE%E6%8D%A2%E6%B7%B1%E5%A2%A8/)
  - [7 步搞定公众号长文！「晚枫写作搭子」Skill 来了](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E5%86%99%E4%BD%9C%E6%90%AD%E5%AD%90/20261122-%E6%99%9A%E6%9E%AB%E5%86%99%E4%BD%9C%E6%90%AD%E5%AD%90skill-7%E6%AD%A5%E6%90%9E%E5%AE%9A%E5%85%AC%E4%BC%97%E5%8F%B7%E9%95%BF%E6%96%87/)

### 封面侠

- **能做什么**：给公众号、小红书、抖音、知乎、B 站、微博、OG Card、Twitter Card 8 个平台 + 任意自定义尺寸生成封面与配图；小红书 / 抖音有专用竖版模板；每个平台自动适配尺寸与风格档位，渲染后自检字数、文件大小、尺寸、安全区与卡片数。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-cover-hero)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/cover-hero)
  - 在线体验（腾讯 QClaw）：[打开入口](https://qclaw.qq.com/as/BQ2Cw50sNfcy)
  - 注意：生成图片可能调用图像模型或平台额度，费用与权限以项目和平台页面为准。
- **补充说明**：支持 `--article` 自动读 Markdown frontmatter、`--platform wechat,xhs,douyin` 多平台一次出、`--all-platforms` 一键全 8 平台并按平台分子目录；v5.4 起免手改 HTML —— 标题 / 主文案 / 副标题可命令行注入，也可交互模式逐步问。
- **相关文章**：
  - [我做了个「封面侠」Skill：一个文章，8 个平台的封面一次出](https://www.python4office.cn/ads/ai/tools/%E5%B0%81%E9%9D%A2%E4%BE%A0/20261116-%E5%B0%81%E9%9D%A2%E4%BE%A0skill-8%E4%B8%AA%E5%B9%B3%E5%8F%B0%E5%B0%81%E9%9D%A2%E9%85%8D%E5%9B%BE%E4%B8%80%E6%AC%A1%E7%94%9F%E6%88%90/)

### 晚枫爆款数据分析

- **能做什么**：把多平台账号后台数据采集、归类、解析，计算每千播放涨粉与收藏，做爆款归因并产出月度运营报告。核心口径是每千播放涨粉 / 收藏而不是播放量，能识别真爆款与伪爆款，报告里带数据范围声明与反例。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-hit-ops)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-hit-ops)
  - 注意：需要你提供账号后台导出的数据文件；具体数据格式与流程以项目 README 为准。
- **相关文章**：
  - [1.3 万播放只换 2 个关注，「晚枫爆款数据分析」开源了](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E7%88%86%E6%AC%BE%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90/261205-%E6%99%9A%E6%9E%AB%E7%88%86%E6%AC%BE%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90-1.3%E4%B8%87%E6%92%AD%E6%94%BE%E5%8F%AA%E6%8D%A22%E4%B8%AA%E5%85%B3%E6%B3%A8/)

### 选题雷达

- **能做什么**：7×24 小时监控全网热搜，按关键词过滤 + 热度打分，支持记忆去重，避免 7 天内重复推荐。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-hot-topic-radar)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/hot-topic-radar)
  - 注意：热搜源与访问权限取决于外部站点，具体配置以项目 README 为准。
- **相关文章**：
  - [我做了个「选题雷达」Skill：全网热搜自动收集，7 天不重复推](https://www.python4office.cn/ads/ai/tools/%E9%80%89%E9%A2%98%E9%9B%B7%E8%BE%BE/20261116-%E9%80%89%E9%A2%98%E9%9B%B7%E8%BE%BEskill-%E5%85%A8%E7%BD%91%E7%83%AD%E6%90%9C%E8%87%AA%E5%8A%A8%E6%94%B6%E9%9B%86%E6%89%93%E5%88%86/)

### AI热点选题

- **能做什么**：从 AIHOT 拉取 AI 领域热点，通过两问选择一条值得写的选题，并建立任务目录。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-aihot-topic-selector)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/aihot-topic-selector)
  - 注意：依赖网络访问 AIHOT 热点数据，具体配置以项目 README 为准。
- **相关文章**：
  - [我做了个「AI 热点选题」Skill：每天自动筛出 1 条值得写的](https://www.python4office.cn/ads/ai/tools/AI%E7%83%AD%E7%82%B9%E9%80%89%E9%A2%98/20261116-aihot%E9%80%89%E9%A2%98skill-%E6%AF%8F%E5%A4%A9%E8%87%AA%E5%8A%A8%E9%80%89%E4%B8%80%E6%9D%A1/)

### 公众号保存侠

- **能做什么**：不登录、不用浏览器，把公众号文章保存成单个 MHTML 文件（HTML + base64 内嵌图片，离线可看）；支持批量保存并生成 index.md 清单。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-mp-saver)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/mp-saver)
  - 注意：v2.0 起零依赖，只需要 Python 3 标准库（按项目 README）。请仅保存你有权留存的内容。
- **相关文章**：
  - [我做了个「公众号保存侠」Skill：不用浏览器、不用登录，存成单个文件](https://www.python4office.cn/ads/ai/tools/%E5%85%AC%E4%BC%97%E5%8F%B7%E4%BF%9D%E5%AD%98%E4%BE%A0/20261116-%E5%85%AC%E4%BC%97%E5%8F%B7%E4%BF%9D%E5%AD%98%E4%BE%A0skill-%E4%B8%8D%E7%99%BB%E5%BD%95%E5%AD%98%E6%88%90%E5%8D%95%E4%B8%AA%E6%96%87%E4%BB%B6/)

## 工具与开发

### 晚枫速读侠

- **能做什么**：把 PDF、Word、PPT、Excel、图片、音频等 15+ 格式文档转成 Markdown，并按需生成一句话总结、结构化摘要或完整副本；基于 Microsoft MarkItDown。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-doc-speedreader)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/doc-speedreader)
  - 注意：PDF / 音视频等部分格式转换需要安装对应依赖，具体要求以项目 README 为准。
- **相关文章**：
  - [AI 读文档又慢又贵又错？这个 Skill 让它快 10 倍、准 10 倍、省一半 token](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E9%80%9F%E8%AF%BB%E4%BE%A0/20260721-doc-speedreader-MarkItDown%E5%B0%81%E8%A3%85%E7%9A%84%E6%96%87%E6%A1%A3%E9%80%9F%E8%AF%BBSkill/)

### 晚枫知识库

- **能做什么**：为任意项目生成结构化仓库 Wiki 知识库文档，帮助人和 Agent 快速理解项目，含项目概述、核心功能、API 参考、开发者指南等。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-repowiki-generator)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/repowiki-generator)
  - 注意：生成过程主要由 AI 工具执行，建议用版本管理查看生成结果；具体见项目 README。
- **相关文章**：
  - [我把「晚枫知识库」Skill 发布到 SkillHub 了：让 AI 读懂项目，生成整套 Wiki](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E7%9F%A5%E8%AF%86%E5%BA%93/20261112-%E6%99%9A%E6%9E%AB%E7%9F%A5%E8%AF%86%E5%BA%93skill%E4%B8%8A%E7%BA%BFSkillHub-%E4%B8%BA%E4%BB%BB%E6%84%8F%E9%A1%B9%E7%9B%AE%E7%94%9F%E6%88%90%E4%BB%93%E5%BA%93Wiki/)

### 晚枫个人网站

- **能做什么**：对话式引导创建个人网站，5 种类型任选：博客、知识库、AI 导航站、作品集、简历；选定技术栈与目标目录后一键生成可运行项目并自动打开预览。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-personal-website-builder)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/personal-website-builder)
  - 注意：内置 Netlify / Vercel / Cloudflare / CloudBase / GitHub Pages 部署方案与故障排查手册；部署涉及托管平台账号与权限，上线前请先看部署安全红线文章；平台费用以所用服务为准。
- **相关文章**：
  - [别让 AI 部署公司网站：5 条必须先知道的红线](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99/20261117-%E6%99%9A%E6%9E%AB%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99skill%E9%83%A8%E7%BD%B2%E5%AE%89%E5%85%A8-%E5%88%AB%E8%AE%A9AI%E9%83%A8%E7%BD%B2%E5%85%AC%E5%8F%B8%E7%BD%91%E7%AB%99/)
  - [我把「晚枫个人网站」Skill 发布到 SkillHub 了：5 步对话，从建站到部署](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99/20261112-%E6%99%9A%E6%9E%AB%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99skill%E4%B8%8A%E7%BA%BFSkillHub-5%E6%AD%A5%E5%AF%B9%E8%AF%9D%E7%94%9F%E6%88%90%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99/)
  - [我的建站搭子 skill，入职腾讯 QClaw 了！动动嘴就能建网站](https://www.python4office.cn/ads/tencent/qclaw/260701-%E6%88%91%E7%9A%84skill%E5%85%A5%E8%81%8C%E8%85%BE%E8%AE%AFQClaw%E4%BA%86/)
  - [我做了个「建站搭子」skill：对话 4 轮，5 种个人网站一键生成](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99/20260701-%E5%BB%BA%E7%AB%99%E6%90%AD%E5%AD%90skill-%E5%AF%B9%E8%AF%9D%E5%BC%8F%E7%94%9F%E6%88%90%E4%B8%AA%E4%BA%BA%E7%BD%91%E7%AB%99-5%E4%B8%AA%E7%B1%BB%E5%9E%8B%E4%B8%80%E9%94%AE%E9%80%89%E6%8B%A9/)

### 晚枫开源管家

- **能做什么**：给零基础用户做开源项目陪跑：找到项目 → 讲清用途 → 拉下来跑起来 → 读懂它 → 改一处用出效果；也能反向把项目发布到 GitHub、生成项目文档。每次打开先问「今天想找哪方面的 AI 项目？」，选完方向自动跑遍国内外主流开源平台找项目。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 开放平台：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=VzFsbMIdXah8FqxDwGh7sC&sig=KFPsw8U_-RWvzi-r)
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-opensource-housekeeper)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/opensource-housekeeper)
  - 注意：推送到 GitHub / AtomGit 等平台需要对应账号与权限；本项目的文章中还提供过 AtomGit 镜像入口，具体以项目 README 为准。
- **相关文章**：
  - [免费装1个Skill，AI成本降低一半，适配所有AI](https://www.python4office.cn/wanfeng-opensource-housekeeper-ep2-20261223/)
  - [不会用 GitHub？15 个术语翻译成人话，免费让 AI 带你跑通开源项目](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E5%BC%80%E6%BA%90%E7%AE%A1%E5%AE%B6/20261117-%E6%99%9A%E6%9E%AB%E5%BC%80%E6%BA%90%E7%AE%A1%E5%AE%B6%E4%B8%8A%E6%9E%B6WorkBuddy-15%E4%B8%AAGitHub%E6%9C%AF%E8%AF%AD%E7%BF%BB%E8%AF%91%E6%88%90%E4%BA%BA%E8%AF%9D/)
  - [不懂代码，也能用好开源：我做了个 Skill，带你挖出 GitHub 的 AI 宝藏](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E5%BC%80%E6%BA%90%E7%AE%A1%E5%AE%B6/20261112-%E6%99%9A%E6%9E%AB%E5%BC%80%E6%BA%90%E7%AE%A1%E5%AE%B6skill%E4%B8%8A%E7%BA%BFSkillHub-%E5%B8%A6%E5%B0%8F%E7%99%BD%E6%8A%8A%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE%E7%9C%9F%E6%AD%A3%E7%94%A8%E8%B5%B7%E6%9D%A5/)
  - [我做了个「开源搭子」skill：零基础也能秒推 GitHub，国内自动切镜像](https://www.python4office.cn/ads/tencent/qclaw/20260701-%E5%BC%80%E6%BA%90%E6%90%AD%E5%AD%90skill-%E9%9B%B6%E5%9F%BA%E7%A1%80%E4%B9%9F%E8%83%BD%E7%A7%92%E6%8E%A8GitHub/)

### 晚枫AI加速器

- **能做什么**：解决「AI 越用越慢」这件事。自动发现本机装着的 AI 客户端（WorkBuddy、Qoder、Trae、CodeBuddy、Codex、Claude、ChatGPT、ima 等，未登记的新客户端也会扫出来），按「系统层 → 索引层 → 数据层 → 日志层 → 会话层」五层取证：交换空间占用、负载、跨应用内存总量、各应用数据体积排行、日志报错量、索引与会话产物、重复安装与进程残留。先只读体检拿到硬指标，再按性价比给处置动作，最后分级清理——默认只预演不删。macOS、Linux、Windows 三平台通用，只依赖 Python 标准库。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 开放平台：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=Ofc5cqpvVPhdI1dJsgXYKh&sig=JXObHCTN9suPTNzG)
  - WorkBuddy 客户端内：「专家·技能·连接器」→ 技能 → 搜「晚枫AI加速」，「推荐」和「SkillHub」两栏都能看到，点加号安装（2026-12-31 在 WorkBuddy 5.13.2 实测）。
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-ai-speed)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-ai-speed)
  - 注意：MIT-0 开源；数据库文件、会话历史、技能与项目、配置与密钥不进清理范围，真正清理需要加 `--apply` 并再次确认。
- **相关文章**：
  - [WorkBuddy越用越慢？5种原因，我做了个免费AI加速器](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%ABAI%E5%8A%A0%E9%80%9F%E5%99%A8/261231-WorkBuddy%E8%B6%8A%E7%94%A8%E8%B6%8A%E6%85%A2-%E5%85%8D%E8%B4%B9AI%E5%8A%A0%E9%80%9F%E5%99%A8/)

### 晚枫免费AI选择器

- **能做什么**：通过两个问题（想用 AI 做什么、打算怎么用）从实测池里挑 2–3 个现在能上手的免费 AI 工具、Token/API 或本地开源模型，附教程、保质期判断与踩坑提醒。推荐池只来自已实测 / 已写过的内容 + 自有 AI 导航站收录，未实测必标注；过期或复核超 30 天的活动不出卡，资格不够先给条件备选；不打分、不排名、不卖课、不写死会过期的额度。
- **怎么开始 / 在哪里用**：
  - WorkBuddy 开放平台：[打开入口](https://www.workbuddy.cn/share/asset?shareCode=OinSMEdFhdCn4kPW03nbTE&sig=NLR3-8ZLrp4reMsN)
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-free-ai-selector)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-free-ai-selector)
  - 注意：只推荐实测过或自家导航站收录过的内容，活动与免费额度会变化，最终以官方页面为准；不宣称所有推荐永久免费。
- **相关文章**：
  - [WorkBuddy 里装个 Skill，帮你挑免费的 AI](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E5%85%8D%E8%B4%B9AI%E9%80%89%E6%8B%A9%E5%99%A8/261207-%E5%85%8D%E8%B4%B9AI%E9%80%89%E6%8B%A9%E5%99%A8%E6%80%8E%E4%B9%88%E7%94%A8-%E5%9B%9E%E4%B8%A4%E4%B8%AA%E6%95%B0%E5%AD%97%E6%8B%BF%E4%B8%89%E5%BC%A0%E5%8D%A1/)
  - [我做了个选免费 AI 的工具，源码全公开，装上就能白嫖](https://www.python4office.cn/ads/ai/tools/%E6%99%9A%E6%9E%AB%E5%85%8D%E8%B4%B9AI%E9%80%89%E6%8B%A9%E5%99%A8/261203-101%E6%9D%A1%E9%87%8C%E6%8C%913%E4%B8%AA-%E6%88%91%E7%9A%84%E5%85%8D%E8%B4%B9AI%E9%80%89%E6%8B%A9%E5%99%A8%E5%8F%AA%E9%97%AE%E4%B8%A4%E5%8F%A5%E8%AF%9D/)

### 免费大模型查找器

- **能做什么**：通过 3 轮对话，帮你找出当前能免费使用的大模型（直接使用、软件内置或平台免费额度）。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-free-ai-models)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/free-ai-models)
  - 注意：免费额度、活动与可用性会变化，以各平台官方页面为准。
- **相关文章**：
  - [我做了个「免费大模型查找器」Skill：3 轮对话，问出现在能白嫖的大模型](https://www.python4office.cn/ads/ai/tools/%E5%85%8D%E8%B4%B9%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%9F%A5%E6%89%BE%E5%99%A8/20261116-%E5%85%8D%E8%B4%B9%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%9F%A5%E6%89%BE%E5%99%A8skill-3%E8%BD%AE%E5%AF%B9%E8%AF%9D%E9%97%AE%E5%87%BA%E8%83%BD%E7%99%BD%E5%AB%96%E7%9A%84%E5%A4%A7%E6%A8%A1%E5%9E%8B/)

### WorkBuddy积分

- **能做什么**：WorkBuddy 成长中心每日积分领取、猫猫旅行和盲盒操作。
- **怎么开始 / 在哪里用**：
  - SkillHub 安装：[打开入口](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-workbuddy-daily-credits)
  - GitHub 开源源码：[打开入口](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/workbuddy-daily-credits)
  - 注意：需要 WorkBuddy 账号，实际积分规则、活动与奖励以 WorkBuddy 官方页面为准。
- **相关文章**：
  - [我做了个「WorkBuddy 每日积分」Skill：签到、派猫猫、开盲盒，一条命令](https://www.python4office.cn/ads/ai/tools/WorkBuddy%E7%A7%AF%E5%88%86/20261116-workbuddy%E7%A7%AF%E5%88%86skill-%E7%AD%BE%E5%88%B0%E7%8C%AB%E7%8C%AB%E7%9B%B2%E7%9B%92%E8%87%AA%E5%8A%A8%E9%A2%86/)

## 维护说明

- 新增或更新 Skill 入口时，同步修改本页（`hexo/hexo/source/_posts/ads/ai/tools/skill/README.md`），由 Hexo 生成固定地址 `/wanfeng-skills/`。
- 版本号取自各目录 `SKILL.md` frontmatter 的 `version` 字段（2026-12-31 核对），以仓库当前状态为准。
- 仓库 `skills/` 下还有两个目录不属于本页：`mograph-pro-pay`（私有支付宝按任务授权适配器，不公开上架、不单独售卖）与 `recut-cover-studio`（第三方 Recut 的封面工作台插件，作者非晚枫工作室），都不计入上面 23 个。
- 入口可用性、价格与权益会变化，以各平台页面和项目仓库的最新说明为准；未核实的渠道不要加入本页。
