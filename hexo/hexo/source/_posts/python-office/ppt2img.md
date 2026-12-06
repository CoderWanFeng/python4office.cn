---
title: 1行Python代码，把PPT转成图片
date: 2023-03-05 22:25:14
tags: python-office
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
    <a target="_blank" href='https://github.com/CoderWanFeng/python-office'>
    <img src="https://img.shields.io/github/stars/CoderWanFeng/python-office.svg?style=social" alt="github star"/>
    </a>
    	<a target="_blank" href='https://gitee.com/CoderWanFeng//python-office/'>
		<img src='https://gitee.com/CoderWanFeng//python-office/badge/star.svg?theme=dark' alt='gitee star'/>
	</a>
	<a target="_blank" href='https://atomgit.com/CoderWanFeng1/python-office'>
		<img src='https://atomgit.com/CoderWanFeng1/python-office/star/2025top.svg?theme=dark' alt='atomgit star'/>
	</a>	
	<a target="_blank" href='https://atomgit.com/CoderWanFeng1/python-office'>
<img src="https://static.pepy.tech/badge/python-office" alt="PyPI Downloads">
</a>
<a href="https://www.bilibili.com/cheese/play/ss982042944">
  <img src="https://img.shields.io/badge/AI-学习AI-red" alt="实战">
</a>
    	<a href="https://www.python4office.cn/wechat-group/">
  <img src="https://img.shields.io/badge/加入-AI交流群-brightgreen" alt="AI交流群">
</a>

</p>


大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)。

今天给大家分享一个Python自动化办公的专用库python-office的最新功能：1行代码，实现PPT转为图片。

更多功能，请见官网：[开源中国推荐：python-office自动化办公，每个功能只需一行代码，做到了真正的开箱即用。](https://www.python-office.com/)

## 1、上代码


首先，下载python-office，下载教程之前录制过了，大家可以去看看~

[点我直达](https://www.bilibili.com/video/BV1pT4y1k7FH)


其次，1行代码调用ppt转图片的功能。
```python
import office

office.ppt.ppt2img(input_path=r'D:\test\py310\ppt_test\程序员晚枫的文档.pptx',
                   output_path=r'D:\test\py310\ppt_test',
                   img_type='png')
```

## 2、参数说明

一共有3个参数，作用分别如下：

- input_path：必填，待转换ppt的存放位置和名称
- output_path：选填，转换后的图片存储的位置，会自动生成一个和ppt同名的文件夹。可以不填，默认值：‘./’
- img_type：转换的图片类型，可以填：jpg或者png，可以不填，默认值：jpg

## 更多功能

- [后厂村：中国“硅谷”，遍地985，天天996](https://mp.weixin.qq.com/s/MSJ3t1hC3JmuGAorbkJyog)
- [普通人如何追上ChatGPT的风口？](https://mp.weixin.qq.com/s/uBqSV1QkX9JrvIkYexQy6A)
- [天呐！1行Python代码，收集微信群信息，聊天机器人太简单了~](https://mp.weixin.qq.com/s/t3TEkwR_MMaKmetSL1jsAA)


---


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
