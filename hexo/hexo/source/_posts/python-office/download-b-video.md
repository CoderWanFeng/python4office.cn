---
title: 用Python下载B站视频？1行命令搞定，悄悄用
date: 2022-08-16 16:05:25
tags: python-office
cover: https://images.unsplash.com/photo-1518770660439-4636190af475?q=80&w=1200&auto=format&fit=crop
---




![](https://www.python-office.com/api/img-cdn/python-office/you-get/cover.jpg)

大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)。

本周**知识星球：Python读者圈**里的同学，给我提了一个问题：
> B站的课程很好，但是上班没有网，也不想用B站的视频缓存功能。**怎么把B站的视频下载下来，存到百度网盘里看？**

安排~！

## 1、解决思路

我把这个功能集成到[自动化办公的专用库python-office](http://t.cn/A6aWzuyn)里了，所以你只需要做2步：

1. 下载python-office库
2. 在电脑终端里输入下载视频的命令

我们一起来操作一下~
<!-- more -->

## 2、下载python-office

安装python-office这个库

- 这行命令的作用：下载 + 更新；
- 如果你之前用过这个库，也要运行一下这行命令，进行一下更新。否则没有本文功能。

```
pip install -i https://mirrors.aliyun.com/pypi/simple python-office -U
```

运行这行命令之前，你的电脑里必须有python环境。

如果你的电脑里还没有python环境，去看这个``6分钟的傻瓜式安装视频：https://www.bilibili.com/video/BV1Q44y1u7rV``

## 3、在电脑终端里输入下载视频的命令
打开你电脑的任意一个文件夹，
1. mac系统用户：直接打开你的终端，App列表里就可以直接找到，
2. windows系统用户：如下图所示打开终端，
  - 在文件路径的位置，``输入cmd，然后敲击回车``，会弹出一个黑色的终端。
3. 在终端中输入：``you-get https://www.bilibili.com/video/BV1pT4y1k7FH`` (后面的这个链接，可以替换成你想下载的视频的链接)

> 如果有的教程有几百集（分P），那你就在上面这个命令的后面，加一个空格和一个参数：``-l``（小写的L），例如：``you-get https://www.bilibili.com/video/BV1wB4y1w7KV -l``

![](https://www.python-office.com/api/img-cdn/python-office/you-get/cmd.jpg)


**快去试试吧~**

> 如果我有没说清楚的，或者在使用过程中有问题，欢迎大家在评论区和我交流~

----


---

![](https://cos.python-office.com/ads/fuli/all-1.jpg)

![](https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/auto-work.jpg)

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
