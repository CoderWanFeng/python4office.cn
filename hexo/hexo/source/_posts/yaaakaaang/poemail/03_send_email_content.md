---
title: 发送纯文字邮件
date: 2025-05-13 19:50:32
tags: [poemail]
cover: https://images.unsplash.com/photo-1677442136019-235d647109c6?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->
#  一、填写qq邮箱授权码
打开文件 poemail/course/code/test_files/3-send_mail_content.py

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747137158510.jpg)

鼠标移到这个括号后面，然后按下键盘的删除键，一直删到 “=”后面。

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747137516383(1).jpg)

然后你们把上一章得到的qq邮箱授权码，用英文的引号包裹住，写在后面，就像这样。

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747137790647.jpg)


#  二、填写你的qq邮箱

用刚才的方法，把这里改成你的 qq邮箱

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747137890748(1).jpg)

就像这样

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138008245.jpg)

#  三、填写收件人qq邮箱

还是老方法修改第三行

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138071396.jpg)

比如

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138211124(1).jpg)

#  四、填写抄送人qq邮箱

正文和主题不用多说了，不过这里的抄送人还是要多提一嘴

这里框起来的就是抄送人的qq邮箱

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138306004.jpg)

如果需要抄送人的话，我们还需要做一点修改。

首先把鼠标移到反括号 )  的前一位，然后输入 `, msg_cc=msg_cc`  

注意，有一个逗号

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138471730.jpg)

就像这样

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138616552.jpg)

#  五、运行代码

鼠标移到第三个文件，然后鼠标右键单击

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138727482.jpg)

找到有三角形这行，鼠标左键单击它就可以了。

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747138812298.jpg)

#  六、运行效果
运行日志显示发送成功

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747203918847.png)

在网易邮箱也收到了邮件

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1747204141595.jpg)


## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
