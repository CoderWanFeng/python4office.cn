---
title: 入门案例！批量识别身份证自动保存为Excel文件，1行Python代码实现
date: 2024-04-24 23:33:40
tags: [poocr,python-office,开源项目]
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->

![入门案例！批量识别身份证自动保存为Excel文件，1行Python代码实现](https://images.pexels.com/photos/1181263/pexels-photo-1181263.jpeg?auto=compress&cs=tinysrgb&w=800)
![入门案例！批量识别身份证自动保存为Excel文件，1行Python代码实现](https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop)

大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)，全网同名

今天给大家分享1行Python代码就可以实现的功能：**批量识别身份证，自动保存为Excel文件。**



## 1、先上代码

识别身份证并且写入Excel功能，调用了python的免费第三方库：poocr。

直接上代码，看到这里，提醒一下还没有安装Python的同学，可以看一下我主页的全套免费教程，跟着我免费下载和安装一下Python。

```python
# 安装这个库
pip install poocr
```

```python
（左右滑动，查看全部）

# 运行这个库
import poocr

# pip install poocr
import poocr

tencent_id = '免费开通方法：https://b23.tv/TTo4QTc'
tencent_key = '免费开通方法：https://b23.tv/TTo4QTc'

poocr.ocr2excel.IDCardOCR(input_path=r'test_files/程序员晚枫的身份证.jpg',
                          output_excel='./test_files/身份证识别结果（程序员晚枫）.xlsx',
                          id=tencent_id, key=tencent_key)
```
运行结果如下:

- https://mp.weixin.qq.com/s/JefHbzYpE5GXP4f1g1ncyg


## 2、代码说明
poocr是一个具有ocr功能的python第三方库，支持识别100多种场景下的文字识别，例如：发票、驾驶证、身份证等。全部功能的介绍，点击查看👉Python实现图片文字提取，准确率高达99%，100多个功能全给你！

底层实现应用的是腾讯提供的AI功能，其中id和key需要配置一下腾讯AI的id和key，每个人都有1000次的免费额度。

免费配置1000次额度的方法，请查看这个视频教程，👇

- [OCR文字识别](https://b23.tv/TTo4QTc)


## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
