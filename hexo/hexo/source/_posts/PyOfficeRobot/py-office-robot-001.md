---
title: 又一个微信聊天机器人横空出世了，人人可用！
date: 2022-09-12 15:50:11
tags: [Python, AI编程]
cover: https://images.unsplash.com/photo-1517077304055-8e7232e8e848?w=800&h=400&fit=crop
---



<!-- more -->

![又一个微信聊天机器人横空出世了，人人可用！](https://images.unsplash.com/photo-1517077304055-8e7232e8e848?w=800&h=400&fit=crop)

又一个微信聊天机器人横空出世了，人人可用！

![](https://www.python-office.com/api/img-cdn/robot/wechat/cover.jpg)

之前给大家分享过一个微信机器人：[一个15分钟的视频，教你用Python创建自己的微信聊天机器人！](https://www.bilibili.com/video/BV1Q64y1Z7TB/)

但是这个机器人，需要基于网页版才能用；然而很多朋友的微信，是不能登录网页版微信的。

> 有没有一种微信机器人，任何人的微信都可以用，不需要网页微信功能呢？


在经过技术检索和开发以后，支持所有微信使用的：**PyOfficeRobot**来啦~

## 1、安装PyOfficeRobot

1行命令，安装PyOfficeRobot这个库
```
pip install -i https://mirrors.aliyun.com/pypi/simple PyOfficeRobot -U
```

## 2、微信机器人

先来一个简单的功能：**自动给指定好友发送消息。**

```
# 首先，将PyOfficeRobot模块导入到我们的代码块中。
from PyOfficeRobot.core.WeChatType import *

# 获取当前微信客户端
wx = WeChat()
# 获取会话列表
wx.GetSessionList()
# 向某人发送消息（以`文件传输助手`为例）
msg = '你好~我是程序员晚枫，全网同名，感谢点赞 + 转发'
who = '文件传输助手'
wx.ChatWith(who)  # 打开`文件传输助手`聊天窗口
# for i in range(10):
wx.SendMsg(msg)  # 向`文件传输助手`发送消息：你好~
```

## 3、功能说明

我最近开源了这个库的全部源代码，功能正在开发中，欢迎大家参与开发~

- ⭐GitHub：https://github.com/CoderWanFeng/PyOfficeRobot

---

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
