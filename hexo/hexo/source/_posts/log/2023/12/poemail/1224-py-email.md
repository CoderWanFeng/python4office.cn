---
title: Python终于可以操作邮件了
date: 2023-12-24 01:16:17
tags: 自动化办公
cover: https://images.unsplash.com/photo-1677442136019-235d647109c6?q=80&w=1200&auto=format&fit=crop
---


<!-- more -->

![Python终于可以操作邮件了](https://images.pexels.com/photos/1181263/pexels-photo-1181263.jpeg?auto=compress&cs=tinysrgb&w=800)
![Python终于可以操作邮件了](https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=800&h=400&fit=crop)

大家好，这里是程序员晚枫，正在all in [AI编程实战](https://www.bilibili.com/cheese/play/ss982042944)。

今天给大家分享一个可以**用1行代码**自动收发邮件的Python第三方库：``poemail``。

这个库主要有4个功能：

- 1行代码，发送邮件
- 1行代码，发送带附件的邮件
- 1行代码，下载所有收件箱里的附件
- 连接微信机器人，进行邮件的自动收发

今天主要给大家分享前面3个功能，最后一个机器人的功能，后面专门写一篇文章给大家分享。

直接上代码吧！


## 下载

下载很简单，用下面这一条命令就可以了，👇

```shell
pip install poemail
```

## 发邮件

```python
import os

key = os.getenv('EMAIL_KEY')#授权码
msg_from = os.getenv('EMAIL_FROM')#发件
msg_to = os.getenv('EMAIL_TO')#收件人
msg_subject = '程序员晚枫的邮件主题'
msg_cc = '抄送人的邮箱@163.com'
content = '程序员晚枫的邮件正文'

import poemail

poemail.send.send_email(key=key, msg_from=msg_from, msg_to=msg_to, msg_subject=msg_subject, content=content)
```

## 发邮件（带附件）

发送带附件的邮件，只需要给上面的代码，加一个参数。

```python
import os

key = os.getenv('EMAIL_KEY')#授权码
msg_from = os.getenv('EMAIL_FROM')#发件
msg_to = os.getenv('EMAIL_TO')#收件人
msg_subject = '程序员晚枫的邮件主题'
msg_cc = '抄送人的邮箱@163.com'
content = '程序员晚枫的邮件正文'

# 附件列表，可以写多个
attach_files = [r'./test_files/4-send_mail_content_file/程序员晚枫.doc',
                r'./test_files/4-send_mail_content_file/0816.jpg']

import poemail

poemail.send.send_email(key=key, msg_from=msg_from, msg_to=msg_to, msg_subject=msg_subject, content=content,attach_files=attach_files)
```


## 批量下载附件

批量下载所有收件箱的附件，只需要1行代码。

```python
import os

import poemail


poemail.receive.receive_email(key='程序员晚枫的邮箱授权码',
                              msg_from='程序员晚枫的邮箱',
                              msg_to='对方的邮箱（可不填）',
                              output_path=r'./test_files/程序员晚枫的附件',
                              status="ALL")

```

-------

关于**Python自动收发邮件**，我接下来会录制一套课程，感兴趣的同学，可以关注下面这个源码仓库，查看课程进度。

- gitee：[https://gitee.com/CoderWanFeng/poemail](https://gitee.com/CoderWanFeng/poemail)
- github:[https://github.com/CoderWanFeng/poemail](https://github.com/CoderWanFeng/poemail)





## 相关阅读

- [给小白的《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)


## 🎓 AI 编程实战课程

程序员晚枫专注AI编程培训，通过 **[《50讲 · AI编程训练营》](https://www.bilibili.com/cheese/play/ss982042944)**，让小白也能用AI做出实际项目。帮你从零上手！

- 👉 **免费试看**：[网盘链接，免费试看前3讲，先看看适不适合自己](https://pan.quark.cn/s/3252b0c315f7)
- 👉 - 👉 **课程报名**：[点击这里报名，现在报名还送书📖](https://r7up9.xetslk.com/s/3978Ig)

想学 AI 的，现在都可以来：[点击加入 · 晚枫AI学习群](https://mp.weixin.qq.com/s/P_o6azd0AwuraLkQQg6t2Q)

![免费用AI](https://atomgit.com/api/v5/repos/python4office/hexo-public/raw/free-ai/%E5%85%AC%E4%BC%97%E5%8F%B7banner-%E5%85%8D%E8%B4%B9%E7%94%A8AI%E5%90%88%E9%9B%86.jpg)
