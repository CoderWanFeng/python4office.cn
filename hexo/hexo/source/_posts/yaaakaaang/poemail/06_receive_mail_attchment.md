---
title: 批量下载邮件的附件
date: 2025-05-14 12:50:32
tags: [poemail]
cover: https://images.unsplash.com/photo-1677442136019-235d647109c6?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->
<span style="font-size:20px;"><span style="color:#66a3e0;">如果你是教师或培训师，会收到大量学生提交的作业或项目文件； </span></span>

<span style="font-size:20px;"><span style="color:#66a3e0;">如果你参与了一个项目，团队成员会给你发送大量设计稿、文档等； </span></span>

<span style="font-size:20px;"><span style="color:#66a3e0;">如果你是一家公司的财务，会收到大量包含发票、财务报表的邮件； </span></span>

<span style="font-size:20px;"><span style="color:#66a3e0;">无论是什么职业，如果你有大量的邮件附件需要下载，那么这篇文章会为你节省大把的时间去做你想做的事！ </span></span>

#  一、打开文件

双击鼠标左键第六个文件

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747197779534.jpg)

#  二、修改授权码和qq邮箱

打开文件后，把这两行分别改为你的授权码和qq邮箱

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747197845098.jpg)

就像这样

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747197942432(1).jpg)

#  三、指定下载位置

接下来就是指定把附件下载到哪了，比如你要下载到 `E:\poemail\tests`这个文件夹下

你就把 ` output_path=`的后面修改为 `r'E:\poemail\tests'`，注意仍然是用英文引号

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747198100502.jpg)

#  四、指定下载未读邮件的附件，还是全部邮件的附件

如果是要下载未读邮件的附件

就把 ` status=`的后面修改为 `"UNSEEN"`，就像这样

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747198289009.jpg)

如果是要下载全部邮件的附件
就把 ` status=`的后面修改为 `"ALL"`，就像这样

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747198428116.jpg)

#  五、运行代码

鼠标移到第六个文件，然后鼠标右键单击

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747198529061.jpg)

找到有三角形这行，鼠标左键单击它就可以了。

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747198578410.jpg)

#  六、运行效果

首先可以看到我这里有两封未读邮件

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747206494057.jpg)

我们在这里设置为  UNSEEN，然后日志显示成功

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747206720575.jpg)

接下来打开 E:\poemail\tests 这个文件夹，会看见有以  序号 + 发送人的邮箱地址命名的文件夹

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747206818413.jpg)

打开文件夹能看见附件被正确的下载下来了

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747206935914.jpg)

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
