---
title: PDF转Word，1行Python代码就够了，免费用
date: 2023-11-20 10:16:17
tags: 自动化办公
cover: https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=1200&auto=format&fit=crop
---




<!-- more -->
<p align="center" id='进群-banner-AI'>
    <a target="_blank" href='https://www.python4office.cn/wechat-group/'>
    <img src="https://raw.atomgit.com/user-images/assets/5027920/87fc1ca4-1a6c-47b8-b234-3e323a1aa827/aiq.jpg" width="100%"/>
    </a>   
</p>

<p align="center">
	👉 <a target="_blank" href="https://www.python-office.com/">项目官网：https://www.python-office.com/</a> 👈
</p>
<p align="center">
	👉 <a target="_blank" href="https://www.python4office.cn/wechat-group/">本开源项目的交流群</a> 👈
</p>



<p align="center" name="atomgit">
	<a target="_blank" href='https://atomgit.com/CoderWanFeng1/python-office'>
		<img src='https://atomgit.com/CoderWanFeng1/python-office/star/2025top.svg?theme=dark' alt='atomgit star'/>
	</a>	
	    <a target="_blank" href='https://github.com/CoderWanFeng/python-office'>
    <img src="https://img.shields.io/github/stars/CoderWanFeng/python-office.svg?style=social" alt="github star"/>
    </a>
    	<a target="_blank" href='https://gitee.com/CoderWanFeng//python-office/'>
		<img src='https://gitee.com/CoderWanFeng//python-office/badge/star.svg?theme=dark' alt='gitee star'/>
	</a>
	<a target="_blank" href='https://atomgit.com/CoderWanFeng1/python-office'>
<img src="https://static.pepy.tech/badge/python-office" alt="PyPI Downloads">
</a>
    	<a href="https://www.python4office.cn/wechat-group/">
  <img src="https://img.shields.io/badge/加入-AI交流群-brightgreen" alt="AI交流群">
</a>

</p>




大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)。

今年十一假期没出去旅游，在家里更新一套原创课程，点击查看👉[给小白的《50讲Python自动化办公》](https://mp.weixin.qq.com/s/3eVM6XX8DHRVjp2PDWOhsA)。

所有功能，都只需要1行代码，非常适合非程序员入门Python使用。

目前全网播放量直逼100w+，其中第4讲：PDF转Word，在百度的播放量已经达到了30w+。

**今天就免费给大家分享一下这一讲的代码。**



## 代码

PDF换Word功能，来自第三方库：``python-office``，免费下载命令：

```python
pip install python-office
```

下载之前，你需要安装Python和PyCharm，教程我也给大家准备好了：

- Python安装：https://www.python-office.com/course/docs/50-01-python.html
- PyCharm安装：https://www.python-office.com/course/docs/50-02-pycharm.html
- pip使用：https://www.python-office.com/course/docs/50-03-pip.html

```python
## Win用户
import office

office.pdf.pdf2docx(file_path=r'd://程序员晚枫的文件夹/小破站也叫程序员晚枫.pdf')

## Mac用户 & Linux用户
import popdf

popdf.pdf2docx(file_path=r'd://程序员晚枫的文件夹/小红薯也叫程序员晚枫.pdf')
```

## 注意事项

使用过程中，看到大家在视频评论区有一些问题，这里统一回复一下：

- 安全吗？这个代码没有任何联网功能，如果不放心，你甚至可以断网使用，代码不会上传你的文件。
- 扫描件PDF可以转换吗？不支持。
- 代码使用免费吗？你直接复制这篇文章的代码就行了，免费。

----


大家在使用代码过程中有任何问题，都欢迎在评论区和我交流哟~👇


## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
