---
title: 如何用Python创建1个空白的Excel文件？
date: 2024-01-09 16:32:08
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




大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)，元旦假期给大家更新了一套课程：[给小白的《6讲 · Python自动收发邮件》（完结）](https://mp.weixin.qq.com/s/XYIVihTmBUtxGha24QJ-yg)。

今天继续给大家分享**Excel自动化办公**的内容：**如何用Python创建一个空白的Excel文件？**

## 前文回顾

在去年发布的课程：[给小白的《50讲 · Python自动化办公》（完结）](https://mp.weixin.qq.com/s/3eVM6XX8DHRVjp2PDWOhsA)中，分享过**自动创建带模拟数据的Excel文件**。👇

- [是真的！Python可以创建Excel了，1行代码就能模拟真实数据，AI办公还会远吗？](https://www.bilibili.com/video/BV18m4y1u7Kq/?buvid=&is_story_h5=false&mid=qMItlNpUNhCu1MnTH%2FJ7Ew%3D%3D&share_medium=iphone&share_pattern=placard&share_plat=ios&share_session_id=D4F498EB-69F0-47F6-987B-8B2E41BC59E9&share_tag=s_i&spmid=united.player-video-detail.0.0&timestamp=1704814497&unique_k=lYda8Fz&vd_source=dcea3feb81b702defb6006f671564224)

然而这个功能有一个我不满意的地方：没法生成空白的Excel，但因为需求不紧急，所以我一直没有优化。

最近我想出一套新的课程：Python + Excel自动化办公，其中第一讲就是自动创建一个空白的Excel文件，所以就必须优化一下了。

优化后的使用方法如下。


## 上代码

自动创建空白Excel文件的功能，依然来自第三方库：poexcel，下载命令如下，👇

```shell
pip install poexcel -U
```

创建空白Excel，只需要1行代码，👇。

```python
import poexcel

poexcel.fake2excel(rows=0, path='./test/test.xlsx')
```

## 相关课程

- [2G资料，Pandas处理Excel配套代码，来啦~](https://mp.weixin.qq.com/s/n5b-C4ZhkhfZmlCTvepM4A)
- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)
- [给小白的《6讲 · Python自动收发邮件》（完结）](https://mp.weixin.qq.com/s/XYIVihTmBUtxGha24QJ-yg)

-----






## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
