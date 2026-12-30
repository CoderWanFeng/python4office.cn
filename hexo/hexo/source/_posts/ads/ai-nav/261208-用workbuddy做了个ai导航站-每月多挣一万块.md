---
title: 我用 AI 做了个网站，每个月多挣一万块，方法全公开
date: 2026-12-08 00:52:00
tags: [公众号文章, AI导航站, WorkBuddy, 联盟推广, AI工具]
categories: [公众号文章, Python自动化办公社区]
cover: https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261208-ai-nav-cover.jpg
description: 我在 WorkBuddy 里用一个技能包搭了个 AI 导航站，半天上线、收录 600 多个工具，一个月带来一万上下的推广分成。这篇把三件事说清楚：站是怎么搭起来的、钱为什么是从「AI 产品太多」里来的、以及为什么真正值钱的不是站而是「意图匹配」。
---

大家好，我是程序员晚枫。

上次发了篇日常照片：[我的AI工作室，3万块搞定，用了哪些设备？](https://mp.weixin.qq.com/s/WelruuDYlXg2AFLAiVvU5w)，接近1w人观看。

看完还有很多人问我：**不上班在家干什么？**今天就给大家讲一个大项目！

因为这个月后台结完账，我还挺惊喜的，因为这个收入我只是搭了个网站。

**一个我自己搭的 AI 导航站，一个月给我带来一万上下的收入。** 而这个站，我没写一行代码，前后花了不到半天。

它叫**白开水 AI 导航**，就是下面这个站，现在开着，随时能点进去看：

> [白开水 AI 导航：https://python4office.cn/ai-nav/](https://python4office.cn/ai-nav/)

这个数字不是我算出来的，是后台能一笔笔查到的。下面是提现记录：左边三列是申请金额、手续费和税费，做了模糊处理；右边一列是实际到账的钱。

![后台提现记录：右侧一列是实际到账金额，单笔从两千多到一万四不等](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261208-cakegrowth-payout.jpg)

*图片来源：我的后台提现记录实截，敏感数据已模糊处理。*

今天给大家分享一下：怎么建站、怎么赚钱、怎么避坑。

---

## 一、我只说了一句话，它就把站给我搭好了

首先大家看到这个项目要建网站是不是都特别头疼，但是现在有AI了，大家都不用担心，AI会帮你建站。

而且先说真相：**这个站也不是我"做"出来的，是我"说"出来的。**

我在 WorkBuddy 里装了一个叫「晚枫个人网站」的技能包。它支持五种站：博客、知识库、AI 导航站、作品集、简历。

你不需要懂技术，只要把要求说清楚：**「我要做一个 AI 导航站，左边放分类，中间是搜索框，卡片上要有工具简介和跳转按钮。」**

然后它开始干活：选框架、建目录、铺页面、自动打开预览。

中途我改了三次。第一次把九个分类合并成六个，第二次给卡片加一个「赞助」小标签，第三次把搜索框从顶部挪到中间。

改的过程也全是说话，不用碰任何代码。

> 复制到浏览器打开，免费用：https://www.workbuddy.cn/share/asset?shareCode=tJJUNtQ5doOoEBT7nfZbpi&sig=BoNbVKkg6w4wiik8

![WorkBuddy 开放平台上的「晚枫个人网站」技能页：支持博客、知识库、AI 导航站、作品集、简历五种类型](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261208-workbuddy-site-skill.jpg)

*图片来源：[WorkBuddy 开放平台技能页](https://www.workbuddy.cn/share/asset?shareCode=tJJUNtQ5doOoEBT7nfZbpi&sig=BoNbVKkg6w4wiik8)实截，2026 年 12 月 8 日。*

半天之后，白开水 AI 导航上线了，现在站上收了 600 多个工具。

### 真正的变化，是那些没人愿意干的琐事消失了

以前做一个站，卡住普通人的从来不是"想法"，是中间那堆零碎的活：买服务器、配域名、调样式、改手机端、写页面描述、折腾部署。

这些活单拎出来哪个都不难，但凑在一起，就足够让大部分人停在第一步。

现在这堆活被压缩成一句话。剩下的事情只有两件：你想做什么站，以及你打算拿它干什么。

**门槛被挪走之后，能动手的人一下就变多了。** 这才是这件事有意思的地方。

### 换一个 AI，这个 skill 照样能装

还有一件事值得说清楚：**这个skill 并不是 WorkBuddy 专属的。**

「晚枫个人网站」是一个标准的 Agent Skill——一份 SKILL.md，加一套模板和脚本。只要你的 AI 工具支持 skills 目录，把它装进去就能用：Claude Code、Cursor、Windsurf、Codex、Gemini CLI、CodeBuddy 都在支持之列，装的位置就是它们各自的 skills 目录，比如 Claude Code 是 `~/.claude/skills/`，Cursor 是 `~/.cursor/skills/`，Codex 是 `~/.codex/skills/`。

装法有两种，挑一种就行。

**方式一，让 AI 自己装。** 把这个 SkillHub 页面链接发给它，再说一句：

```markdown
请根据 https://skillhub.cn/install/skillhub.md，安装 @user_bf8c5b73/wanfeng-personal-website-builder。
```

页面地址："[晚枫个人网站 · SkillHub](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-personal-website-builder)"。

**方式二，从 GitHub 拉源码。** 仓库是开源的，把 skill 目录拷进 skills 目录，重启一下就能用：

```bash
git clone https://github.com/CoderWanFeng/wanfeng-skills.git
```

**装完之后要做的事只有一件：把「我要做一个 AI 导航站」这句话再说一遍。** 剩下的流程，和你刚才看到的一模一样。

### 站搭好了，还得让全网的人都能访问得到

前面那些活儿，Skill 帮你省掉了大半，但有一件它帮不上：**让这个站被全网的人访问到。**

一个站要真正上线，得有服务器、有域名、该备案的备案、要配 CDN 的配 CDN。这些都不玄学，但琐碎，也是最容易让人半路放弃的地方——很多人的站就死在这一步，前面搭的全都白搭。

我自己这个导航站就架在腾讯云的服务器上。服务器、域名、模板、上线这几件事，腾讯云和阿里云都打包成了建站服务，照着配就行：

> [腾讯云 · 云官网 AI 建站教程：https://curl.qcloud.com/cB99D3qs](https://curl.qcloud.com/cB99D3qs)

> [阿里云 · 万小智 AI 建站教程：https://wanwang.aliyun.com/website/xiaozhi?userCode=t6duaoe1](https://wanwang.aliyun.com/website/xiaozhi?userCode=t6duaoe1)

阿里云这个「万小智」的官方页面写得很清楚：域名备案原生集成，解析和证书无感衔接，选好节点点一下发布就能上线——如果你连备案这一步都嫌麻烦，它替你省的事更多。

具体价格、活动力度和配置档位，以各官方页面当前说明为准。

**我建站成本1年100块都不到，可以忽略不计。**

---

## 二、AI 产品越来越多，愿意为「一个位置」付钱的人就越来越多

站搭好了，接下来是最实际的问题：钱从哪来。

先看我这个站的首页。

![白开水 AI 导航首页：左侧十三类目，中间搜索，卡片上带「赞助」「赞助推广」标签](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261208-ai-nav-home.jpg)

*图片来源：[白开水 AI 导航](https://python4office.cn/ai-nav/)实截，2026 年 12 月 8 日。*

注意卡片上那些红色的小标签：赞助推广。

**每一个标签背后，都是一个 AI 产品愿意为"这个位置"付钱。**

我接的是一家叫 CakeGrowth 的联盟营销平台。它做的事很朴素：把 AI 产品和小网站、博主、内容号连起来。品牌方出佣金，流量方出位置，中间按效果结算。

| 谁 | 出什么 | 拿什么 |
|---|---|---|
| 品牌方（AI 产品方） | 推广佣金 | 曝光和转化 |
| 流量方（我这样的小站、博主、内容号） | 一个展示位置 | 按效果结算的分成（注册、付费） |

下面这个链接是我的推广链接，点进去注册就能开始接推广任务。不过先说清楚：光注册没用，你得有自己的一个流量位置——公众号、小站、博客、小红书都行。

如果走我这个链接，注册或者审核卡住了，可以找我：aiwf365，我帮你问问。我跟平台那边有对接，可以帮你把话递到、催一下，流程能走得快一些——不过批不批、批多快，还是得他们那边定。

> [CakeGrowth 联盟营销平台：https://cakegrowth.cn/?partner=27DB22047EAA](https://cakegrowth.cn/?partner=27DB22047EAA)

![CakeGrowth 首页：首个专注 AI 应用的一站式联盟营销平台，300+ 合作伙伴](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/261208-cakegrowth-home.jpg)

### 为什么现在推广任务特别多

道理不复杂，反过来想一遍就明白。

一个 AI 产品要活下去，只有两条路：要么用户自己找上来，要么花钱把人拉过来。

问题是现在 AI 产品太多了。同一个功能，能找出七八家做得差不多的。模型能力越来越接近，价格战打得越来越狠，产品之间的差距，很多时候只差一个界面和一个说法。

**能力同质化之后，胜负就挪到了"谁先被看见"上。**

而"被看见"这件事，恰恰是所有 AI 公司最缺、也最愿意花钱买的。

于是就有了我这种位置：一个每天有人来看工具的站，一个能决定"你点进去先看到谁"的地方。

品牌方买的是曝光，我卖的是注意力。这笔交易里，没有谁在割谁。

### 一万块是怎么来的

具体到我的账上，道理就一行字：**用户从我的站点了链接，用了产品，我按效果拿一笔分成。**

不是包月广告，不是坑位费，是按结果结算。

一个月下来一万上下。好的时候多一点，差的时候少一点，取决于那个月有多少人真的从站上走出去、真的把产品用起来。

---

## 三、真正值钱的不只是导航站，是你踏进了 AI 的这一波

到这里，很多人会以为关键在"有个站"。

不是。

**站只是容器。真正值钱的是——AI 还在野蛮生长的时候，你没有站在旁边看，你踏进去了。**

一个人一辈子能赶上的机会不多，这波是真的在眼前，而且窗口还开着。

问题是，大多数人还没走到"怎么赚到钱"这一步，就已经卡住了。

### 大家都学了一堆 AI 技术，却还是赚不到钱

你可能也这样：学过一堆提示词技巧，装了几十个 AI 工具，报过几门课，收藏了不知道多少个"AI 神器"清单。

然后呢？

做副业接不到单，账号做起来没流量，想卖个东西没转化。天天看着别人晒收益，越看越慌。

**这不是懒，也不是笨，这是几乎所有人都会走的那条弯路。**

### 病根不在你笨，是没学到真本事

问题出在"学"这个动作上。

你学到的全是二手知识——从别人的总结里抄，从别人的教程里抄。收藏的时候很爽，真要用，一条都用不上。

那什么才算真本事？至少三样。

**你知道这个工具在什么场景下会翻车**，换个提示词姿势就不灵了。

**你能自己跑通一条从输入到交付的完整链路**，而不是照着步骤走完一遍。

**你知道客户到底在为什么付钱**，凭什么选你不选别人。

这三条，看教程永远学不会。

### 真本事只能从实战里长出来

所以我一直主张一件事：学 AI 别只学，得上手跑。

跑不通就换，跑通了就记，记下来变成自己的流程。这个过程很笨，但它长出来的东西才是你的。

我们这代人有个毛病，就是爱埋怨上一辈。

"他们当年怎么不多买几套房？""他们那会儿怎么就敢 all in？"

说实话，不是他们比我们聪明，是他们那一波红利更确定——闭着眼睛做也能吃到。

而 AI 这一波，人更多、变化更快、套路更深，光靠"等一个确定的机会"是等不来的。

**只能一步一个脚印，自己动手去抓。**

### 这个方法不是我的独家，每个人都能参与

看到这儿，可能会有个疑问：这是不是只有我这种天天写东西的人能做？

不是。

这个站我搭了不到一天，用的是一个开源的 Skill，源码都放出来了——照着第一节那套做，从建站到上线，你自己也能走一遍。

**你现在缺的不是工具，是"把一件事从想法跑到有人买单"这个闭环本身。** 而跑通第一个闭环，最省力的入口就是做一个自己的小站：它足够小，小到你今晚就能上线；它足够具体，具体到你能判断哪个链接带来了点击、哪个没有。

第一笔分成可能只有几十块。但你真正赚到的不是那几十块，是**"我能把一件事跑通"这个能力**。

这东西别人教不了你，只能你自己跑一遍。

所以别光看着。**先建一个站，先跑通第一单。** 房地产那波红利我们没赶上，AI 这波还来得及。

---

你呢？如果给你一个不需要写代码就能搭起来的站，你最想拿它装什么？

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)

💬 **来评论区聊聊**：如果你也做了一个站，你最想把它做成哪一类——导航站、作品集，还是纯记录？我看看有没有人是奔着"先搭起来再说"去的。

**想找人一起把 AI 真正用起来？**

一个人摸索 AI，很容易从入门到放弃。

除了这个导航网站，我还做了几个能接单的skill，大家可以去试试：

- [跑通了！我的AI自动剪视频Skill可以接单赚钱了，以后不用熬夜了](https://mp.weixin.qq.com/s/0CdoTTp5fXtkG7-xnJ3uSg)
- [下载 5000 多次，「晚枫数字人」我开源了，增加了长视频路线](https://mp.weixin.qq.com/s/WlaRqVkplgkH5_W3kxYMwg)

**「晚枫AI学习群」**是我建的 AI 实战社群：不转发资讯，不贩卖焦虑。不会就问，卡住就发，报错就截图。

入口在这儿，照着点就行："[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)"。

**只想看视频、暂时不想进群？**

也可以。我在视频号开了个会员专区：每周至少更 1 个视频，每个 10 分钟左右，对着电脑从头做到尾，不是念 PPT。内容就三类——我真在做、或者亲眼见过的 AI 实战案例；各地做培训时听到的一线问题；还有我自己跑通过才讲的免费 AI 和免费生成视频的方法。

价格：84 个微信豆一个月，折合约 8 元，按月订阅，随时能取消。

入口、二维码和更新节奏都写在下面这一篇里："[视频号「程序员晚枫」会员专区](https://mp.weixin.qq.com/s/kPBwnUNMbZfiEqYfTd414A)"。

**科技不高冷，AI很好用。**

我是晚枫，关注我，带你一起玩AI！

### 参考链接

下面这些链接都能直接复制。

- [晚枫个人网站 Skill · WorkBuddy 技能页：https://www.workbuddy.cn/share/asset?shareCode=tJJUNtQ5doOoEBT7nfZbpi&sig=BoNbVKkg6w4wiik8](https://www.workbuddy.cn/share/asset?shareCode=tJJUNtQ5doOoEBT7nfZbpi&sig=BoNbVKkg6w4wiik8)
- [晚枫个人网站 · SkillHub 安装页：https://skillhub.cn/skills/user_bf8c5b73/wanfeng-personal-website-builder](https://skillhub.cn/skills/user_bf8c5b73/wanfeng-personal-website-builder)
- [wanfeng-skills 开源仓库 · personal-website-builder：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/personal-website-builder](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/personal-website-builder)
- [WorkBuddy 官网：https://www.workbuddy.cn/](https://www.workbuddy.cn/)
- [白开水 AI 导航站：https://python4office.cn/ai-nav/](https://python4office.cn/ai-nav/)
- [腾讯云 · 云官网 AI 建站：https://curl.qcloud.com/cB99D3qs](https://curl.qcloud.com/cB99D3qs)
- [阿里云 · 万小智 AI 建站：https://wanwang.aliyun.com/website/xiaozhi?userCode=t6duaoe1](https://wanwang.aliyun.com/website/xiaozhi?userCode=t6duaoe1)
- [CakeGrowth 联盟营销平台（我的邀请链接）：https://cakegrowth.cn/?partner=27DB22047EAA](https://cakegrowth.cn/?partner=27DB22047EAA)
- [晚枫AI学习群：https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)
- [视频号「程序员晚枫」会员专区：https://mp.weixin.qq.com/s/kPBwnUNMbZfiEqYfTd414A](https://mp.weixin.qq.com/s/kPBwnUNMbZfiEqYfTd414A)

## 相关阅读

- [日入 1000 后，我把个人网站开源了，手把手带你实现](https://mp.weixin.qq.com/s/3azwYvNCFoCoinyBhmobZg)
- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/mp/appmsgalbum?__biz=MzI2Nzg5MjgyNg==&action=getalbum&album_id=4586425053705060352#wechat_redirect)
- [WorkBuddy 里装个 Skill，帮你挑免费的 AI，实现Token自由](https://mp.weixin.qq.com/s/hyeBohkvd7FQAneoUyYriA)
