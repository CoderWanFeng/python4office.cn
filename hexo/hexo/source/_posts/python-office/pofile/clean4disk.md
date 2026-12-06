---
title: 你的隐私堪忧！彻底清空磁盘，只需要1行Python代码
date: 2024-03-11 20:41:49
tags: [Python,自动化办公]
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---



<!-- more -->

![你的隐私堪忧！彻底清空磁盘，只需要1行Python代码](https://images.pexels.com/photos/1181263/pexels-photo-1181263.jpeg?auto=compress&cs=tinysrgb&w=800)
![你的隐私堪忧！彻底清空磁盘，只需要1行Python代码](https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop)

大家好，这是程序员晚枫，小红书/B站都叫这个名字。

今天给大家分享Python自动化办公的第81个功能：彻底抹除磁盘的使用记录。

## 使用场景

哪怕你不是明星，每次换电脑的时候，也会很头疼硬盘里的数据怎么彻底删除。

因为只是简单的右键删除，市面上有大量的磁盘恢复工具可以恢复。尤其是换工作需要还电脑的时候，不懂抹除使用记录的人交上去的电脑，毫无隐私可言。

> 能恢复的原因也很简单：因为磁盘存储内容的时候，就像在平地上建房子。你右键删除，只是删除了房子的门牌号，但是房子还在。这就是为什么回收站里的东西，可以轻易的100%的还原。

有什么办法可以彻底抹去自己的磁盘记录，无论任何方式都不可能恢复呢？

今天给大家分享一个Python的方式。

## 上代码

先上代码，再解释原理。

假如现在你的电脑里删除了文件以后，还剩下100G的空间，运行下面这1行代码，会把剩下的这100G保存过数据的痕迹全部抹除。

运行完成后，电脑里依然剩余100G的空间。

```python
# pip install pofile -U
import pofile

pofile.clean4disk(r"c://")  # 不写参数，默认抹除所有磁盘
```
### 参数说明

可以不填任何参数，如果要指定磁盘，替换掉括号里的磁盘名即可。

## 原理

上面说磁盘存东西就像在平地上建房子，彻底抹除的方法就是把房子全部推到。

而磁盘上推倒房子的方法，就是写满0或者1，因为计算机里面只有0和1。

使用这1行代码，就可以把磁盘里所有的空间都写满0。

但是不用担心，写完以后程序会自动释放这段磁盘空间，还你一个没有房子的平地。



## 相关课程

- [给小白的《50讲 · Python自动化办公》（完结）](https://mp.weixin.qq.com/s/3eVM6XX8DHRVjp2PDWOhsA)
- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)
- [给小白的《6讲 · Python自动收发邮件》（完结）](https://mp.weixin.qq.com/s/XYIVihTmBUtxGha24QJ-yg)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
