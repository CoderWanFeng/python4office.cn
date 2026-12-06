---
title: C语言学习笔记
date: 2025-06-29 8:56:36
tags: [wwp,c语言]
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->
# 内存对齐
本质：用空间换时间

![image.png](https://raw.atomgit.com/user-images/assets/5027920/73fa2315-5683-4c70-8109-8fd8cedb1dcd/image.png)
![image.png](https://raw.atomgit.com/user-images/assets/5027920/8c94445b-4d76-4e95-a2c1-e06f4e48adc4/image.png)
**eg：该结构体中最大的数据类型是double 8个字节 目前算完以后占20个字节，做偏移，距离20最近的8的整数倍就是24**

备注：对齐模数可以改为2的n次方

# 光标
![image.png](https://raw.atomgit.com/user-images/assets/5027920/12cbde89-8a83-4c40-bcc8-81196e54e24f/image.png)

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
