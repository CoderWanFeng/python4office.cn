---
title: WorkBuddy付费Skill上架，6步讲明白
date: 2026-11-19 12:13:00
tags: [公众号文章, WorkBuddy, Skill, 技能上架, 按月订阅]
categories: [公众号文章]
cover: https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261119-workbuddy-skill-publish.jpg
---

<!-- more -->

大家好，我是程序员晚枫。

自己做的 Skill，除了分享给朋友，能不能放到 WorkBuddy 里，让别人付费使用？

**可以。我上架的「[晚枫自动剪视频-Pro](https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj)」，截图时后台已有 3 位付费用户，累计收入 26.73 元。**

金额不大，但让我高兴的是：自己整理出来的工作方法，真的有人愿意付费。怎么上架、怎么买断或按月收费？这篇按 6 步讲清楚。

![WorkBuddy 收入变现后台，累计收入26.73元、付费人数3人](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261119-workbuddy-skill-income.jpg)

*图：晚枫自己的收入后台，已裁剪脱敏；来源：[WorkBuddy 开放平台：https://open.workbuddy.cn/](https://open.workbuddy.cn/)。数字仅为截图时状态，不代表收益承诺。*

先说明：**累计收入不等于已经到账。** 图里的账户余额是 26.85 元，可提现是 0 元，三个数字不能混着看，后面会说结算规则。

> 上架付费 Skill，卖的是能复用的工作方法，不是给一段提示词贴个价格就结束了。

本文依据官方文档及我的实际后台整理，规则核对日期为 2026 年 11 月 19 日；后续变化以平台页面与协议为准。

---

## 一、先把身份和收款开通，个人也能做

### 第1步：入驻平台，不用先注册公司

打开 [WorkBuddy 开放平台：https://open.workbuddy.cn/](https://open.workbuddy.cn/)，注册或登录后，按引导完成主体认证。

**个人可以入驻。** 准备本人中国大陆二代身份证、实名手机号、能接验证码的邮箱，以及能做人脸识别的手机。

目前个人认证仅支持上述证件，一张身份证只能认证一个个人主体。以前认证过的，先找回原账号，别反复换号尝试。

有营业执照的企业、个体工商户等，走企业认证，按官方指引准备营业执照、管理员信息并完成验证。

认证结果在「设置 → 认证信息」查看；对外展示的名称在「设置 → 开发者信息」核对。

### 第2步：开通收入变现，认证不等于能收款

进入左侧「收入变现」，阅读开通条件后，按顺序完成：

1. **填写资料**：个人填写真实姓名、证件、手机号及收款信息；企业按页面补齐企业资质、法人或联系人及对公收款信息。
2. **等待资料审核**：不通过就按页面原因修改，再提交。
3. **微信签约**：审核通过后按提示扫码，在微信端确认签约。

签约成功才算开通收入变现。身份认证是确认「你是谁」，这一环节是建立「钱怎么结算」的关系，别把两件事当成一件。

资料只在官方页面填写，不要把身份证、银行卡信息发进公开群或装进技能包。

---

## 二、先让技能跑得通，再把它上传

### 第3步：准备完整技能包，别只交一句提示词

Skill 到底是什么？可以把它理解成给 AI 的工作手册。

大模型负责理解和推理，Skill 告诉它：什么时候接这个任务、先做什么、参考哪些材料、最后交出什么。它不是重新训练一个模型，也不会凭空让 AI 获得访问文件或调用服务的权限。

**真正值得付费的，是你把反复试出来的方法整理成了别人也能用的流程。** 把「请专业一点」复制十遍，并不会自动变成专业版。

已有 Skill 的读者，先按官方规范检查文件。没有的，可以在 WorkBuddy 客户端进入「专家·技能·连接器 → 技能 → 技能市场」，点右上角「添加技能 → 创建技能」，跟着对话把需求说清楚。

官方要求技能文件夹中必须有 **`SKILL.md`**，它是主说明文件；参考资料放 `references/`，执行任务需要的工具文件放 `scripts/`，模板放 `templates/`，后三类按需提供。

`SKILL.md` 顶部有一块格式化信息，叫 frontmatter。官方要求这 8 项必填：

- `name`：技能标识。
- `display_name`、`display_name_en`：中英文展示名称。
- `description`：用途和触发词。
- `description_zh`、`description_en`：中英文简短介绍。
- `version`：版本号；`author`：作者或合作方名称。

正文再写清操作步骤、交付结果、限制和失败时怎么办。可选的 `examples_zh`、`examples_en`，会展示在详情页「试试这样用」。

不熟悉格式，可以把自己的技能文件交给 AI，再附上文末的官方技能文档，请它逐项检查缺失项。**AI 整理完，你仍要实际运行验收。**

建议至少测试：正常材料能交付、材料不全会追问、运行失败有清楚提示。打包前检查参考文件是否齐全，移除个人密钥、客户资料和电脑专属路径，也确认素材、字体及第三方工具允许这样分发。

### 第4步：创建技能，上传 ZIP 后核对展示信息

回到开放平台，进入 **「发布管理 → 技能 → + 创建」**，按页面提示上传技能 ZIP 包，补全基础信息和能力配置。

压缩的是准备好的完整技能目录，不能只交一个缺少附件的说明文件。具体上传限制以当时页面提示为准。

![WorkBuddy 发布管理中的技能列表与创建入口](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261119-workbuddy-skill-publish.jpg)

*图：晚枫的技能管理页，已遮盖实名头像及资产标识；来源：[WorkBuddy 开放平台：https://open.workbuddy.cn/](https://open.workbuddy.cn/)。封面同图。*

这张图里，有的技能「已发布」，有的还在「审核中」。**创建成功不等于已经上架。**

上传后重点检查三件事：

- **名称和简介**：读者能看懂「给它什么，它交付什么」。
- **使用示例**：给具体任务，不要只写「帮我处理一下」。
- **使用边界**：需要什么材料、账号或外部服务，有没有另外的费用。

解析失败，先按官方文档检查文件结构、必填项与引用文件；仍不行，再联系官方邮箱 `openworkbuddy@tencent.com`，不要反复上传同一个问题包。

---

## 三、收费先想清楚，上架之后还要维护

### 第5步：选买断或月付，再提交审核

完成收入变现开通后，在发布流程的收费设置中选择「付费」，再选模式、填价格：

| 模式 | 用户获得什么 | 更适合什么 |
| --- | --- | --- |
| 一次性付费 | 永久使用权限 | 功能稳定的技能 |
| 按月付费 | 订阅期内使用权 | 持续更新或服务 |

这里的买断，是该资产的使用权限，不是买走著作权，也不代表用户调用外部模型、接口或算力都免费。按月付费到期后需要续费，具体购买与续费方式看页面提示。

我的「[晚枫自动剪视频-Pro](https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj)」，截图时详情页显示「¥9购买」「9元/无限次」，是一次性付费的实际例子。**9 元是这个技能当时的价格，不是平台统一定价。**

![晚枫自动剪视频-Pro付费详情，显示9元购买及使用示例](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261119-workbuddy-skill-buyout.jpg)

*图：WorkBuddy 内的实际技能详情，已裁去无关信息；来源：[WorkBuddy 官网：https://www.workbuddy.cn/](https://www.workbuddy.cn/)。页面为截图时状态。*

官方有一条很重要的提醒：

> 资产选择是否付费后，后续将不支持修改，请确认后再发布资产。

所以不要先随手选免费，再把「以后转收费」当成既定计划。这条讲的是免费或付费属性，不能理解成所有价格设置都不能调整；其他修改能力以后台为准。

检查内容、价格、使用范围后提交审核。按反馈补充或修改，审核通过后按页面流程完成发布，确认状态为「已发布」。审核时长和提审额度看自己的后台，不要把截图里的额度当成统一标准。

### 第6步：用买家的视角验收，再看账单和提现

发布后，通过技能卡片「分享」获取入口，也可以去客户端技能市场查看详情。核对名称、示例和价格；条件允许时，请一位真实使用者走完整的购买与使用流程。

**本地能跑，不代表上架后一定能跑。** 官方说明付费资产有加密防护、在云端运行，但不代表你的本地文件、额外工具和外部服务都自动可用。尤其视频、图片处理类技能，要验证实际交付结果。

需要维护时，可在卡片使用「更新版本」；不再提供服务时，结合平台规则处理，不要只顾分享链接、不顾用户反馈。

收入在「收入变现」查看，重点记住：

- **退款**：一次性和按月付费目前均支持 7 天无理由退款；同一资产最多可退款 3 次，超过后无法再购买。
- **提现**：官方规则是订单产生 30 天后，才可在页面按提示跳转微信提现，不是收到订单就立即到账。
- **费用**：平台会收服务费，微信支付会收支付手续费。官方当前文档没有列明具体比例，以页面及签约规则为准。

对账要看交易与结算明细，不能拿售价直接当净收入，也不能根据一张后台截图反推费率。

---

上架门槛里，最值得花时间的其实不是填表，而是让一个陌生人也能靠你的 Skill 把事情做成。

**先交付一个可靠的小结果，再考虑让更多人付费。** 那 26.73 元对我的意义，是这条路有人真正走到了购买这一步，不是「挂上去就有收入」的保证。

如果把你最熟悉的一件工作做成 Skill，你会先做什么？评论区说说。

**科技不高冷，AI很好用。**
我是晚枫，关注我，带你一起玩AI！

### 参考链接

- [晚枫自动剪视频-Pro · WorkBuddy 技能页：https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj](https://www.workbuddy.cn/share/asset?shareCode=l6Db2M9PIgSq7zGj98JuOD&sig=UpntKZbYiI8mJ8uj)
- [WorkBuddy 开放平台：https://open.workbuddy.cn/](https://open.workbuddy.cn/)
- [官方入驻与认证指南：https://open.workbuddy.cn/docs/onboarding](https://open.workbuddy.cn/docs/onboarding)
- [官方技能结构与字段规范：https://open.workbuddy.cn/docs/skill](https://open.workbuddy.cn/docs/skill)
- [官方收入变现、付费与退款规则：https://open.workbuddy.cn/docs/monetization](https://open.workbuddy.cn/docs/monetization)
- [官方平台介绍与接入流程：https://open.workbuddy.cn/docs/what-is-open-platform](https://open.workbuddy.cn/docs/what-is-open-platform)

## 相关阅读

- [我做了个「晚枫AI动画」Skill：8 种视频风格，WorkBuddy里免费用](https://mp.weixin.qq.com/s/AIz8Lo9CtQuQhu2YNkVaUg)
- [WorkBuddy 开发者沙龙重庆第二场：别「问」AI，去「派活」](https://mp.weixin.qq.com/s/ademgQIrsH0MqcX6YeHziQ)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai.jpg)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)
