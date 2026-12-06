---
title: 某宝动漫头像一张50元？1行Python代码实现，别再去交智商税了
date: 2022-06-21 11:33:40
tags: python-office
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---



![car](https://www.python-office.com/api/img-cdn/cartoon-img.jpg)


大家好，我是Python程序员晚枫。


今天，给大家介绍python-office今天刚刚更新的功能：**1行代码，生成动漫头像**。


听说某宝需要50块钱一张？别再去交智商税了！

<!-- more -->

![某宝动漫头像一张50元？1行Python代码实现，别再去交智商税了](https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop)


## 1. 安装python-office
安装很简单，在有python环境的电脑上，只需要执行下面这一行命令。
> 如果你之前使用过python-office这个库，也需要执行一下，可以下载到最新版本~

安装
```
pip install -i https://mirrors.aliyun.com/pypi/simple python-office -U
```
如果你的电脑里还没有安装python环境，可以看一下下面这个6分钟的傻瓜式安装教程，有电脑就能操作~
安装教程：[https://www.bilibili.com/video/BV1Q44y1u7rV](https://www.bilibili.com/video/BV1Q44y1u7rV)

## 2. 生成动漫头像
直接上代码！

代码
```
# 导入这个库：python-office，简写为office
import office

# 1行代码，实现 人像转动漫头像
office.image.img2Cartoon(path = 'd://image//程序员晚枫.jpg')

# 参数说明：
# path:存放自己真人照片的位置 + PDF的文件名，例如：d://image//程序员晚枫.pdf
```
直接运行以上代码，就会得到一张转化后的动漫头像了。

>程序可能需要运行20秒左右。

## 3.全部功能
1行代码实现复杂功能，是不是使用起来很方便？


> 项目已被收录进【开源中国】、【Python官网】等平台，所有功能，免费给大家使用：[GitHub](https://github.com/CoderWanFeng/python-office)


## 4. python-office库，近期添加的功能

- [生成二维码、翻译、提取音频、重命名文件/文件夹、图片加水印](https://mp.weixin.qq.com/s/4Pt0YWakkPhfEWVMHwXe8g)
- [实现Word批量转换PDF](https://mp.weixin.qq.com/s/eBn3N_FEx1dlC_-ttmlOwg)
- [一行Python代码，给PDF文件添加水印，快速而且免费~](https://mp.weixin.qq.com/s/yJDs5RoytRL5hl-ybXkZOA)

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
