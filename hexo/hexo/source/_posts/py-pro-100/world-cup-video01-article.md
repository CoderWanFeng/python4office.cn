---
title: Python定时打开世界杯直播，还有小姐姐语音提醒哦~不错过每一场世界杯比赛
date: 2022-11-20 00:37:16
tags: [Python, AI编程]
cover: https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop
---






<!-- more -->

![Python定时打开世界杯直播，还有小姐姐语音提醒哦~不错过每一场世界杯比赛](https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop)

卡塔尔世界杯今晚0点就要开幕了，为了防止大家沉迷工作，忘记看球，小编用50行Python代码写了一个**定时提醒你看球的小程序**，还有**小姐姐语音提醒**哟~🎇

## 1、效果展示 + 源码下载
👇代码运行效果如视频所示👇



赶紧去领取源代码吧，关注下面的公众号：**程序员晚枫**，在后台发生关键词：**世界杯**，就可以24小时自动获取全部代码啦~


## 2、代码说明
获取上面的源代码，在PyCharm里打开，其中重点逻辑介绍如下。👇

### 系统提醒

```python
toaster.show_toast(
    title='世界杯开始',
    msg='大兄弟，看球了！',
    icon_path=r'./icon.jpg',
)
```

### 打开浏览器

```python
webbrowser.open_new_tab(url)  # 打开浏览器
```

### 从视频中提取音乐
```python
office.video.video2mp3(path='./video.mp4', mp3_name='song.mp3')
```
### 播放音乐
```python
def play_song(song):
    file_name = song
    pygame.mixer.init()  # 只初始化音频部分
    # 载入的音乐不会全部放到内容中，而是以流的形式播放的，即在播放的时候才会一点点从文件中读取。
    track = pygame.mixer.music.load(file_name)
    # 播放载入的音乐。该函数立即返回，音乐播放在后台进行。
    pygame.mixer.music.play()
    time.sleep(50)
    pygame.mixer.music.stop()
```
## 3、相关阅读
- [好险！差点被裁，多亏我学了AI](https://mp.weixin.qq.com/s/Jr1bGTob2SU2TTX6q-b2hA)
- [好险！差点被裁，多亏我学了AI](https://mp.weixin.qq.com/s/Jr1bGTob2SU2TTX6q-b2hA)
- [好险！差点被裁，多亏我学了AI](https://mp.weixin.qq.com/s/Jr1bGTob2SU2TTX6q-b2hA)
- [年轻人只想要退休，是多么悲哀的事](https://mp.weixin.qq.com/s/J3il8mIYyeKsh5GHepkLBA)


<p align="center" id='1w副业-banner'>
    <a target="_blank" href='http://t.cn/A6KiaiqK'>
    <img src="https://raw.githubusercontent.com/CoderWanFeng/img-cdn/master/1w-pro.jpg" width="100%"/>
    </a>   
</p>

## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
