---
title: Pandas创建excel，1行代码就行。
date: 2025-07-31 23:41:49
tags: [30讲Python+Excel数据分析]
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---

<!-- more -->

![Pandas创建excel，1行代码就行。](https://images.pexels.com/photos/1181263/pexels-photo-1181263.jpeg?auto=compress&cs=tinysrgb&w=800)



大家好，我是晚枫，用通俗易懂的方式，教小白学python。

**今天，我们开始学习《30讲Python+Excel数据分析》课程的第2讲。**

这一讲是介绍如何用Python一行代码创建excel表格的功能。

我曾经参加过python编程的培训，做过爬虫的项目，当时教我的老师他也有给别人写爬虫的代码。

他的代码不仅能爬取数据，还能直接自动化地生成报表，除此之外还能自动将报表发送到邮件里，这样效率真的提高了很多。

当时，我就很好奇自动化生成报表是如何做到的，到了现在我还是不太会。

说这些其实就是想给大家说明一个需要用python代码自动创建excel表格的场景。

当然了，除了自动生成报表，批量数据处理这个场景也会用到，因为当你有大量数据需要进行批量处理时，比如计算平均值、筛选特定条件的数据等，Python 可以快速完成这些操作，并将结果保存到 Excel 表格中。

基于这些场景需求，我们团队就开发了用Python代码就能实现自动创建excel表格的功能。

怎么样，是不是很好奇我们这个一行代码是如何写的呢？

别急，下面我们会给你娓娓道来。

## 01

虽然，我们这个功能的需求很好理解，就是实现自动创建excel表格的功能，但是关键是我们如何用Python代码来实现。

好吧，这里就不给大家卖关子了，我们直接看代码吧。

代码演示：

```python
# 导入pandas库，并取别名为pd
import pandas as pd

# 插入数据，第一列数据是学号，第二列数据是姓名
df = pd.DataFrame({"学号":[1,2,3],"姓名":["程序员晚枫","python自动化办公社区","会魔法的码农而已"]})
# 设置学号所在的列为索引
df = df.set_index("学号")
# 将创建的excel表格保存到C盘，命名为001.xlsx
df.to_excel(r"C:\Users\zzqyy\Desktop\Pandas玩转Excel\001.xlsx")
print("完成！")
```

好的，通过代码演示，我相信你一定已经学会了该如何使用我们这个脚本。

如果你还没有学会，那就照着我们的代码去手动敲一遍，感受一下敲代码的美妙，等你敲个几遍，相信你就一定能记住这几行代码了。

但是，这里我还是要提醒一下：

要想让这几行代码正常运行，你们需要把运行代码的环境给安装配置好。

不知道如何配置环境的可以看《30讲Python+Excel数据分析》的前面1讲内容，我们真的是手把手地教你如何配置环境的，相信我，一点都不难哈。

## 02

OK，到这里我要告诉大家的是，今天这篇文章教给大家的代码的视频讲解都在《30讲Python+Excel数据分析》这套课程的第2讲内容中了，对讲解视频感兴趣的可以去本套课程中学习一下。

这里不得不说的一点是，我们这个课程每一讲都是独立的案例场景讲解。

所以，你们完全可以根据自己的兴趣找到自己感兴趣的内容优先学习，这个不会影响学习效果的。

当然了，我们这门课程的每一节课都包含：视频、文档、代码、软件和答疑群。

所以你们完全不用担心学不会的问题，可以说，只要你认真跟着学习，认真练习敲代码，没有学不会的可能。

## 写在最后：

我们这套《30讲Python+Excel数据分析》课程具备以下2个特点：

第一，适合小白不需要学习复杂的编程知识，拿来就用。

第二，内容丰富，涵盖热门的数据分析的需求。


所以，如果你对这门[《30讲PythonExcel数据分析》](https://mp.weixin.qq.com/s?__biz=MzUzNTc5NjA4NQ==&mid=2247502505&idx=1&sn=7552c4f09bc5f784e1528c67eb2deec5&scene=21#wechat_redirect)感兴趣，可以点击左边蓝字报名咨询。

![30讲python+excel数据分析海报跳转到付费文章.jpg](https://raw.atomgit.com/user-images/assets/5027920/3b0ef5f6-3839-4f74-b8ab-d244d81d36e7/30讲python_excel数据分析海报跳转到付费文章.jpg)

如果你对这门课程还有想了解的，或者购买后有问题，可以加我微信咨询，**python-office**，备注**888**。















## 相关阅读

- [好险！差点被裁，多亏我学了AI](https://mp.weixin.qq.com/s/Jr1bGTob2SU2TTX6q-b2hA)

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
