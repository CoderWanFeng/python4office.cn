---
title: Python终于可以操作微信了
date: 2023-12-9 13:16:17
tags: 自动化办公
cover: https://images.unsplash.com/photo-1620712943543-bcc4688e7485?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->
![](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/10%E8%AE%B2%E6%9C%BA%E5%99%A8%E4%BA%BA-%E6%A8%AA.jpg)

大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)，只给小白分享有用的**自动化办公**代码。

上次给大家分享了：[Python终于可以操作Office了](https://mp.weixin.qq.com/s/wwzGFIn-282FufnX9oNC7A)，发现大家很喜欢。

> 今天再给大家分享一个受欢迎的内容：**Python操作微信，实现聊天自动化。**



## 1、演示代码

我这次一共整理了10个用Python操作微信机器人的代码。

每个功能都是1行代码就可以调用的，简单粗暴，小白也可以用。

**用自动发消息给大家举个例子**👇

```python
# 首先，将PyOfficeRobot模块导入到我们的代码块中。
import PyOfficeRobot

PyOfficeRobot.chat.send_message(who='程序员晚枫', message='你好，我是你的粉丝')
# who:发给谁
# message:发送的内容
```

以上代码实现的功能是：给程序员晚枫发送一条消息，内容是【你好，我是你的粉丝】。

如果你要使用这1行，你只需修改2个参数：``who(指定发给谁)``和``message（你要发送给的消息内容）``，然后运行代码，就可以实现自动发送消息了。是不是简单易用？

## 2、所有功能

全部10个功能，我都录制了视频，扫码下图直达。👇

图片

- 第1讲：[软件下载和安装](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第2讲：[自动发消息](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第3讲：[自动发文件](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第4讲：[关键词回复](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第5讲：[自定义功能](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第6讲：[定时群发](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第7讲：[获取群信息](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第8讲：[自动加好友](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第9讲：[还有桌面版！](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)
- 第10讲：[AI智能聊天](https://mp.weixin.qq.com/s/g9nejIxuitwRzl5NMi177w)

## 3、补充知识

- [用Python实现微信多开，1行代码免费用](https://mp.weixin.qq.com/s/qlubpfAytr_coV8GilG9RA)
- [用Python发一个优雅的朋友圈，1行代码搞定](https://mp.weixin.qq.com/s/pU0LBPUOaQFm_DmP_K_JDw)

---

以上所有机器人的功能，我都加入了原创课程:[给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)，都是1行Python代码就能实现的，适合纯小白的课程，需要可以加入学习哟~

- 加入学习👉[给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)

大家学习 或 使用代码过程中，有任何问题，都可以加入读者群交流哟~👇


![](https://cos.python-office.com/group/0816.jpg)





## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
