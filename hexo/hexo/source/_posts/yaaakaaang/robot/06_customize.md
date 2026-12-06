---
title: 自定义功能
date: 2025-05-26 13:05:32
tags: [PyOfficeRobot]
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->
#  一、自定义功能

找到左边第六个文件，鼠标左键双击它

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748237589574.jpg)

自定义功能，比如当别人发送“来个密码”时，我们给他生成一个密码

我们就在 keywords 的括号里面新增一行  `"来个密码": office.tools.passwordtools(),`

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748237799119.jpg)

我们要自动回复谁的微信，就在这里填写谁的微信昵称

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748238461852.jpg)

#  二、安装库

我们可以看到这里有一个红色的下划线，代表我们还没有安装 office 这个库

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/04646e6e64c36be832730c446fbd86b.png)

生成密码这个功能需要先安装 office

点击左下角这个矩形 

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748237742514.jpg)

然后输入 `pip install python-office`  接着按下回车

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748240131828.jpg)

可能会安装得有点久。出现 Successfully 就表示安装成功了

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748240298919.jpg)

然后就可以把这个关闭了

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748240333734.jpg)

#  三、运行代码

找到左边第六个文件，鼠标右键单击它

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748238549821.jpg)

然后找到有三角形这行，鼠标左键单击它

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748238592073.jpg)

# 四、运行效果

这时候  Yaaakaaang 给我发 “来个密码”

![](https://raw.atomgit.com/yaaakaaang/pic/raw/main/1748240455187.png)

我就会自动随机生成一个密码，并且回复

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
