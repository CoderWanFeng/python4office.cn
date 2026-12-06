---
title: 用Python爬了雷军的微博，我发现了什么？网友：不OK，绝对不OK！
date: 2022-10-31 01:28:00
tags: Python实战项目
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---



<!-- more -->
![](https://article-1300615378.cos.ap-nanjing.myqcloud.com/%E5%BE%AE%E5%8D%9A%E7%88%AC%E8%99%AB%2Fweibo.jpg)
大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)，今天给大家分享一个爬取微博的项目。


## 使用的框架
只用了一个框架：Scrapy

教程：https://www.bilibili.com/video/BV1LV411m7Ym

## 实现的功能

- 用户信息采集
```
cd weibospider
python run_spider.py user
```

- 用户粉丝列表采集
```
python run_spider.py fan
```
- 用户关注列表采集
```
python run_spider.py follow
```
- 用户的微博采集
```
python run_spider.py tweet
```
- 微博评论采集
```
python run_spider.py comment
```
- 微博转发采集
```
python run_spider.py repost
```
- 基于关键词的微博检索
```
python run_spider.py search
```

## 注意事项

运行之前，改一下自己的cookie。

---

<p align="center" id='1w副业-banner'>
    <a target="_blank" href='http://t.cn/A6KiaiqK'>
    <img src="https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/1w-pro.jpg" width="100%"/>
    </a>   
</p>

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
