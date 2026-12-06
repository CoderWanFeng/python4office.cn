---
title: 少数民族名字总丢 “・”？一行代码让识别秒更精确！
date: 2025-04-15 22:00:17
tags: 码匠er
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---



<!-- more -->
"热娜・艾买提" 变成 "热娜艾买提"，
"巴图・巴特尔" 识别成 "巴图巴特尔"，
甚至在身份证录入时因为 "・" 失踪导致身份核验失败……
对少数民族朋友来说，一个小小的间隔符 "・"，却让办事处处卡壳：考试报名认证不通过、物流地址识别错误、线上身份核验反复报错……

你之前是否有过这些烦恼？

**现在终于有救了！** ，我们的【potx_cloud】库 已完美解决这个问题了，无论是身份证、驾驶证还是手写文档，名字里的"・" 再也不会消失啦！

# 1. 2步实现"・"识别！代码小白也能轻松上手

## 📍 1.1 安装库
> 【potx-cloud】库基于腾讯的API实现发票识别并且生成Excel文件的Python库。
```python
pip install potx-cloud
```
## 📍 1.2 两行代码
```python
import potx

potx.ocr2excel.IDCardOCR2Excel(input_path='test.jpg', id=SecretId, key=SecretKey)
```
只需这2步，就可以轻松解决这个问题啦！

# 2. 腾讯云密钥申请步骤

1. 登录 腾讯云 OCR 控制台，免费开通 "卡证文字识别" 服务；
2. 进入 "访问管理"→"API 密钥管理"，创建并下载SecretID和SecretKey（重要！需妥善保存）；
3. 新用户可领取 1000 次免费识别额度。

> 还有问题就留言找我哦！手把手教你精准识别。

# 3. 效果展示

> 给大家看下识别后的结果吧！

![](https://cdn.jsdelivr.net/gh/wzllby/pic/img/202504152159142.jpg)

![](https://cdn.jsdelivr.net/gh/wzllby/pic/img/202504152159167.jpg)

# 4. 最后

在科技不断发展的过程中，识别少数民族姓名中的间隔符・ 看似是一个微小的功能优化，实则承载着技术对多元文化的深度理解，更折射出科技服务于人的本质追求。这项技术的意义，远不止于修复一个识别 BUG!正如"热娜・艾买提" 不再变成 "热娜艾买提"，当每个名字都能在数字世界中完整呈现，科技便有了温暖的注脚。 快来体验吧！

> 对了，如果你觉得这次优化有点东西，记得「点赞 + 在看」，让更多做发票处理的小伙伴看到这个库～ 咱们下次更新见！有问题添加下二维码。

![](https://cdn.jsdelivr.net/gh/wzllby/pic/img/202504152157373.jpg)

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
