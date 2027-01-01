---
title: 开源作者狂喜！用Qoder维护1.4k Star开源项目，可申请$200
date: 2026-12-23 18:00:00
tags: [公众号文章, Qoder, python-office, 开源, PR审查, RepoWiki]
categories: [公众号文章]
permalink: qoder-open-source-pr-review-20261223/
cover: https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-qoder-pr-review-cover-v3.jpg
description: 好久没看自己的开源项目 python-office，一打开已经 1.4k Star。这篇先用大白话讲清什么是开源项目、python-office 和 Qoder 是什么、为什么用 Qoder 维护它，再看它这一轮干了什么：15 个待审 PR 全处理完（13 合并、2 关闭）、清掉 contributors 历史债、重写贡献流程，还用它维护了项目 Wiki。文末附开源作者可申请 Qoder 开发者通行证 Ultra 的说明（官方标的价值 $200，需提交申请并审核）。
---

[文章封面：https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-qoder-pr-review-cover-v3.jpg](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-qoder-pr-review-cover-v3.jpg)

大家好，我是程序员晚枫。

先说件有点丢人的事：好久没认真看自己的开源项目 python-office 了。这天打开 GitHub 一看——**1.4k Star、317 个 Fork**，我愣了好几秒：哦对，我是个开源作者来着，差点自己都忘了。

老读者可以直接跳过下面两段，新朋友花半分钟补个课。

**什么是开源项目？** 简单说，就是把代码公开放在 GitHub 上，谁都能看、能下载、能改。别人觉得哪里不好，可以自己改好，提交一份「PR」（Pull Request，可以理解成「我改好了，你看要不要合进去」）；作者审核通过，改动就进了主线。我平时做的，就是这样一件事。

**python-office 就是我做的一个开源项目。** 它是给职场人用的 Python 办公自动化库——Excel、Word、PDF、PPT、图片、视频，一行代码干一件事，Apache-2.0 协议，装完就能用。仓库在 GitHub 上，就是现在这样：

![python-office 的 GitHub 仓库首页：1.4k Star、317 Fork、默认分支 develop、173 次提交](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-github-repo.jpg)

*图：python-office 的 GitHub 仓库首页（2026-12-23 截图）· 来源：[python-office：https://github.com/CoderWanFeng/python-office](https://github.com/CoderWanFeng/python-office)*

**再说 Qoder。** 它是一个 AI 编程工具：放进编辑器里，它能读懂整个仓库、帮你改代码、跑命令、跑测试，还能给项目生成一份结构化的 Wiki（它叫 RepoWiki）。

![Qoder 官网首页：全新 Qoder，你的智能体工作台](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-qoder-home.jpg)

*图：Qoder 官网首页（2026-12-23 截图）· 来源：[qoder.com/zh：https://qoder.com/zh](https://qoder.com/zh)*

**我还是 Qoder 大使。** 2026 年 11 月 5 日收到官方录取邮件，原文写的是「恭喜您通过 Qoder 大使计划的首批筛选」「首批申请中，我们最终确认了 30 位大使」。下面写的都是这轮自己动手做的，好的坏的都在（大使邮件里那句提醒，放到最后「不好用的地方」原样贴出）。

![Qoder 大使证书：Qoder Ambassador，Dear 刘兆锋](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-qoder-ambassador-cert.jpg)

*图：Qoder 大使证书（2026-11-05 录取邮件附件）*

**为什么用 Qoder 来维护开源项目？** 因为维护一个开源项目早就不只是「改两行代码」了：要看别人提的 PR、翻源码判断有没有坑、跑测试、解合并冲突、清理旧目录、更新贡献文档，还得把项目 Wiki 维护住。这些事串在一起，最烦的是来回切换：看 diff、翻项目文档、切终端跑测试、再回来写评论。Qoder 在同一个会话里把「读仓库 + 动手执行 + 查文档」接上了——它能读文件、跑 `gh` / `git` / 测试命令，还能查它自己生成的 RepoWiki 了解项目结构。对我来说，省的就是那些「翻」和「切」的时间。

**这一轮的结果先放这儿：** 那天 python-office 压着 15 个待审 PR。我在 Qoder 里把 15 个全部处理完——**13 个合并、2 个关闭**；顺手清掉了 `contributors/` 的历史代码，把贡献指南改成标准 Issue + develop PR 流程，还用 Qoder 的 RepoWiki 维护了项目文档。下面一个个说。

文末还加了一节给开源作者的福利：Qoder 开发者通行证 Ultra，面向开源维护者与活跃贡献者**开放申请**，通过后可免费用 1 个月 Qoder Ultra（含 20,000 Credits，官方标的价值 $200），**需要申请并审核，以官方页面为准**。

<!-- more -->

## 一、那天打开仓库：15 个待审 PR，自动检查一条都没有

审之前（12 月 23 日下午）当场实测：**1382 Star、317 Fork、92 个已合并 PR、15 个待审 PR**，另有 34 个未关闭的 issue。默认分支是 develop，最后一次提交停在 10 月 29 日的 `549bdc9`。

![仓库现状：1382 Star、15 个待审 PR、92 个已合并 PR、0 个自动化检查](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-repo-stats.jpg)

*图：python-office 的 PR 数字 · 晚枫自制插图（数据来自 GitHub API，2026-12-23）*

（首页显示的是四舍五入的 1.4k，API 里精确是 1382，同一个数。）

更要紧的是：仓库里**没有 `.github/workflows`**，15 个待审 PR 的自动检查全是空的，带审查结论的一个也没有。说白了，维护开源项目最怕的不是没人提 PR，是提了没人看。PR 改得对不对，只能人来审。

> [python-office 仓库：https://github.com/CoderWanFeng/python-office](https://github.com/CoderWanFeng/python-office)

这 15 个 PR 里，14 个是 12 月 18 日到 22 日提的，最早一个（#187）11 月 11 日就挂着了。大小差得很远：最小的是 #194，2 个文件 +5 行；最大的是 #190，12 个文件 +2356 行。

| PR | 作者 | 规模 | 提交日期 | 改了什么 |
|---|---|---|---|---|
| #204 | saulships | 2 文件 +84/-1 | 12-22 | 天气爬虫请求头走 `headers=` 并判空 |
| #203 | saulships | 2 文件 +64/-5 | 12-22 | 加密 PDF 错密码时返回 False |
| #202 | saulships | 2 文件 +39/-0 | 12-22 | CLI 子命令位置也接受 `--json` |
| #201 | saulships | 2 文件 +31/-4 | 12-22 | `--json` 模式下错误 JSON 写 stdout |
| #200 | saulships | 2 文件 +6/-2 | 12-22 | 同步 setup.cfg 版本号、补 .gitignore |
| #199 | zengjq37 | 2 文件 +212/-32 | 12-22 | 兼容性横幅改写 stderr |
| #197 | feicijibi-1 | 7 文件 +42/-7 | 12-21 | 金融 TypeError、pdf2docx 默认输出、SplitExcel、CLI help |
| #196 | LycheeTang | 3 文件 +598/-0 | 12-20 | 新增 Word 批量查找替换 docx_replace |
| #195 | Levango7 | 7 文件 +705/-113 | 12-20 | 新增 excel2word |
| #194 | mipo11111q | 2 文件 +5/-0 | 12-20 | 加 py.typed（PEP 561） |
| #193 | Poboking | 5 文件 +28/-3 | 12-19 | 修正 finance t0 的 `--json` 返回类型、decode_qrcode 重复输出 |
| #192 | Poboking | 2 文件 +233/-3 | 12-19 | 为 `po` 命令补齐 video 模块 |
| #190 | 15985799932 | 12 文件 +2356/-0 | 12-19 | Excel 查找替换、条件筛选、多列排序 |
| #189 | zuocheai | 2 文件 +87/-3 | 12-18 | 为 `po` 命令补齐 ppt 模块 |
| #187 | wenxiaotan | 4 文件 +901/-0 | 11-11 | t0 与 Excel 按列拆分修正版 |

*表格数据：在 Qoder 会话里用 `gh pr list` 实测，2026-12-23。*

---

## 二、Qoder 是怎么帮我审这 15 个 PR 的

这次不是让 Qoder 扫一眼 diff 就下结论。我把动作拆成 4 步，每一步都留下能复查的东西：

![我在 Qoder 里审一个 PR 的 4 步](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-pr-review-flow.jpg)

*图：审 PR 的 4 步 · 晚枫自制插图*

**第一步，拉清单。** 用 `gh pr list --state open` 把 15 个 PR 的编号、作者、改动量、提交日期一次列出来，先看规模，再决定先审谁。

**第二步，读 diff，对照上下文。** 用 `gh pr diff` 把改动拉下来，再看它动的文件在本地长什么样。python-office 仓库里有一份 Qoder 之前生成的 RepoWiki（`.qoder/repowiki/zh`，140 篇中文文档，元数据时间 2026-11-07），查项目结构、模块职责很方便，省得从零翻代码。

**第三步，开临时 worktree 跑测试。** 这一步最容易被省掉，也最容易出事。我没有直接改 develop，而是 `git worktree add` 建了个临时目录，把 PR 的 diff 应用上去，跑相关测试，跑完把 worktree 删掉。develop 工作区一点没动。

**第四步，下结论。** 每个 PR 给出「可合并 / 需修改」和依据，而不是一句「看着没问题」。

实际用到的命令不复杂：

```bash
# 1. 列清单
gh pr list --state open --limit 30

# 2. 拉单个 PR 的 diff
gh pr diff 203 > /tmp/pr-203.diff

# 3. 开临时工作区，应用 PR 并跑测试
git worktree add /tmp/po-pr203 --detach HEAD
cd /tmp/po-pr203 && git apply /tmp/pr-203.diff
python3 -m unittest tests.test_code.test_pdf_add_watermark_behavior -v

# 4. 清掉临时工作区
git worktree remove --force /tmp/po-pr203
```

---

## 三、重点拆 3 个：2 个能合，1 个要改

![3 个 PR 的结论：203 可合并、200 可合并、194 要修改](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-pr-review-result.jpg)

*图：3 个 PR 的审查结论 · 晚枫自制插图（审于 2026-12-23）*

| PR | 结论 | 依据 | 后续（12-23 17:25） |
|---|---|---|---|
| #203 加密 PDF 错密码返回 False | 可合并 | 临时 worktree 里 5 个行为测试全过；改法对得上 `decrypt()` 的返回值语义 | 已合并 |
| #200 同步 setup.cfg 版本号 | 可合并 | `office/__init__.py` 里 `__version__` 早就是 1.1.2，setup.cfg 还停在 1.1.1 | 已合并 |
| #194 加 py.typed | 需修改 | setup.cfg 新加的配置节多缩进，被解析成上一条的续行，实际没生效 | 已关闭，未合并 |

这 3 个是文章里重点拆解的对象。实际上**这一轮 15 个 PR 都在 Qoder 里处理完了**：13 个合并、2 个关闭。合并过程中撞了 5 处冲突（`#200` 的 `.gitignore`、`#197` 的 `test_finance_t0.py`、`#201/#202` 的 `test_cli.py`、`#189+#192` 的 `commands.py`/`test_cli.py`、`#195` 的 `skills/excel/__init__.py`），Qoder 按「保留双方改动」逐一解掉；还顺手发现 `tests/test_code/test_tools.py` 和新增的 `test_tools/` 包重名会让 pytest 收集失败，补了提交 `c432f2b` 把它改名为 `test_tools_api.py`。合完跑了 `test_cli.py` 67 个用例、审计回归 11 个用例，全部通过。

审完没多久，我再打开 GitHub 看了一眼：

![GitHub PR 列表：#204、#203、#202、#201、#200、#199、#197 显示 merged 10 minutes ago，#198 显示 closed yesterday](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-github-pr-list.jpg)

*图：GitHub PR 列表，最近一批 PR 在 10 分钟前被合并（2026-12-23 截图）· 来源：[python-office Pull requests：https://github.com/CoderWanFeng/python-office/pulls](https://github.com/CoderWanFeng/python-office/pulls)*

当天 17:22 到 17:25，15 个待审 PR 全部有了结果：**13 个合并进 develop**（#203、#200 都在里面），**#194 和 #187 被关闭未合并**。再看仓库整体：已合并 PR 从 92 变成 105，未关闭 issue 从 34 变成 31，待审 PR 归零；合并后的 develop 推到 `c432f2b`，后面清完 contributors 又推到 `2f82148`。

---

## 四、逐个看这 3 个 PR

### #194：只加 5 行，配置节根本没生效

PR #194 的意图很简单：给 `office` 包加一个空的 `py.typed` 标记文件，按 PEP 561 让类型检查器知道这个包带类型信息。文件本身没问题，问题出在 `setup.cfg` 的写法：

```ini
[options.entry_points]
console_scripts =
    po = office.cli.main:main
    
    [options.package_data]
office = py.typed
```

注意 `[options.package_data]` 前面有 4 个空格。在 setup.cfg 这种 INI 格式里，**缩进的行会被当成上一项配置的续行**，而不是新的配置节。

GitHub 的 Files changed 页面里，这几行看得更清楚：

![GitHub 上 PR #194 的 Files changed：新增空的 office/py.typed，setup.cfg 里 [options.package_data] 缩进在 [options.entry_points] 下面](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-github-pr194-files.jpg)

*图：PR #194 的 Files changed（截于 PR 关闭后）· 来源：[PR #194：https://github.com/CoderWanFeng/python-office/pull/194](https://github.com/CoderWanFeng/python-office/pull/194)*

我把这段追加到本地 setup.cfg 后面，用 configparser 读了一遍：

```python
import configparser

cfg = open("setup.cfg", encoding="utf-8").read()
patched = cfg + "\n    \n    [options.package_data]\noffice = py.typed\n\n"

cp = configparser.ConfigParser()
cp.read_string(patched)
print(cp.sections())
print(repr(cp["options.entry_points"]["console_scripts"]))
```

实际输出：

```markdown
['metadata', 'options', 'options.packages.find', 'options.entry_points']
'\npo = office.cli.main:main\n\n\n[options.package_data]'
```

两点一眼可见：`options.package_data` 这个节根本没被创建出来，`[options.package_data]` 反而变成了 `po = office.cli.main:main` 这一项的值的一部分。

再看 setuptools 实际读出来的结果：

```python
from setuptools.config.setupcfg import read_configuration

cfg = read_configuration("setup.cfg")
print("package_data:", cfg["options"].get("package_data"))
print("entry_points:", cfg["options"]["entry_points"])
```

```markdown
package_data: None
entry_points: {'console_scripts': ['po = office.cli.main:main', '[options.package_data]'], 'office': ['py.typed']}
```

这就有点严重了：**`py.typed` 不会被声明进包里，`po` 命令的入口反而会多出一条名叫 `[options.package_data]` 的非法项**。一个看起来只加了 5 行的 PR，合进去就是这个结果。

改法不复杂：把 `[options.package_data]` 顶格写，顺手删掉行尾空格和多余的空白行。

**这类错，光读 PR 描述和测试是看不出来的**——配置解析出错时它不报错，只是安静地读歪了。

当天 17:25，#194 被仓库 Owner 关闭，没有合并。关闭评论是这么写的：

> `[options.package_data]` 不会被识别为独立 section，`package_data` 实际未生效，`py.typed` 不会被打进 wheel；`office = py.typed` 顶格后会被当成 `entry_points` 下的配置键，破坏 entry point 配置。

![GitHub 上 PR #194 的关闭评论：Owner 指出 setup.cfg 缩进问题，暂不合并并先关闭](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-github-pr194-close.jpg)

*图：PR #194 的关闭评论（2026-12-23 截图）· 来源：[PR #194：https://github.com/CoderWanFeng/python-office/pull/194](https://github.com/CoderWanFeng/python-office/pull/194)*

### #203：返回值终于被接住了

原代码在加密 PDF 分支里是这么写的：

```python
PDF_Passwd = input("请输入PDF密码：")
try:
    pdf_input.decrypt(PDF_Passwd)
except Exception:
    print(f"尝试用密码{PDF_Passwd}解密失败.")
    return False
```

`decrypt()` 的返回值被直接丢掉。可它遇到错误密码并不是抛异常，而是返回 0。于是程序不会 `return False`，会继续往下读页面，直到读页那一步才出问题。

PR #203 把它改成了接住返回值：

```python
try:
    decrypted = pdf_input.decrypt(PDF_Passwd)
except Exception:
    decrypted = 0
if not decrypted:
    print(f"尝试用密码{PDF_Passwd}解密失败.")
    return False
```

同时新增了 2 个测试：错密码返回 False，对密码能生成输出文件。我把 PR 应用到临时 worktree，跑了那个行为测试文件：

```markdown
Ran 5 tests in 0.003s

OK
```

5 个测试 = 原有 3 个 + 新增 2 个，全过。**结论：可合并。**

当天 17:25，这个 PR 被合并进 develop：

![GitHub 上 PR #203 的 Files changed：decrypt 的返回值被接住，加了 if not decrypted 判断；页面显示 Merged](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-github-pr203-files.jpg)

*图：PR #203 的 Files changed（2026-12-23 截图）· 来源：[PR #203：https://github.com/CoderWanFeng/python-office/pull/203](https://github.com/CoderWanFeng/python-office/pull/203)*

几条非阻塞的建议，不影响合入：

- 第 102 行上面的注释还写着「尝试用空密码解密」，现在是在 `input()` 拿到密码之后才调用，注释已经对不上逻辑，建议顺手改掉。
- 新增测试只覆盖了 `decrypt_result=1`，所有者密码会返回 2，最好补一个用例。
- 这个文件开头自己写着「遗留模块，未被 `office.api` 引用」，对外水印接口是 `office/api/pdf.py` 里的 `add_text_watermark`（基于 popdf）。合这个 PR 改的是老路径，别把它当成对外接口的修复。

### #200：不是随手改版本号

PR #200 把 setup.cfg 里的 `version = 1.1.1` 改成 `1.1.2`，还给 `.gitignore` 补了 `.venv/` 和 `.pytest_cache/`。

第一眼像「贡献者自己动版本号」，但我对了下代码：10 月 29 日 #186 那次提交里，`office/__init__.py` 的 `__version__` 已经从 `'1.1.1'` 改成了 `'1.1.2'`，setup.cfg 却一直停在 1.1.1。**所以这个 PR 是补齐漏掉的同步，不是乱改。**

它和 #194 都动了 setup.cfg，但改的是不同位置（一个第 4 行，一个文件末尾），不冲突。至于版本号该不该由贡献者来改，这是维护者的规矩问题，合并时在 commit message 里记一笔就行。**结论：可合并。**

当天 17:25，它也和 #203 一起被合并了：

![GitHub 上 PR #200 的 Files changed：setup.cfg 的 version 从 1.1.1 改成 1.1.2，.gitignore 补了 .venv/ 和 .pytest_cache/；页面显示 Merged](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-github-pr200-files.jpg)

*图：PR #200 的 Files changed（2026-12-23 截图）· 来源：[PR #200：https://github.com/CoderWanFeng/python-office/pull/200](https://github.com/CoderWanFeng/python-office/pull/200)*

---

## 五、PR 合完，Qoder 还顺手干了三件收尾活

### 1. 清掉 contributors：把「没人用得到的提交」迁进正式模块

PR 合完，还有一笔历史债：仓库里一直留着 `contributors/` 目录，里面是 21 个子目录。问题在于 `setup.cfg` 只打包 `office/`，`contributors/` 不随 `pip install python-office` 发布——代码提交了，用户其实用不到，维护成本却一直留着。

我把这件事也交给了 Qoder，在同一个会话里完成：

- **先盘点再迁移**：从 `contributors/` 里翻出仍被 Skill/测试引用的 11 个实现文件，迁入正式模块：9 个 Excel 工具进 `office/lib/excel/`（`excel2csv`、`excel2json`、`excel_column_stats`、`excel_dedupe`、`excel_diff`、`excel_find_replace`、`excel_filter`、`excel_sort`、`excel2word`），`batch_rename_by_excel` 进 `office/lib/file/`，`docx_replace` 进 `office/lib/word/`，并在 `office/api` 暴露成正式 API。
- **测试和文档一起迁**：5 个测试文件迁到 `tests/test_code/`，9 个测试夹具迁到 `tests/assets/excel/`，新增 `skills/word/docx_replace`，10 个既有 Skill 包装去掉对 `contributors` 的依赖、改直接引用 `office/lib`；新增 API 转发测试，相关 212 个用例全部通过。
- **无用内容标记并删除**：旧版转换脚本、历史副本、重复示例、未接入的独立脚本等，在 commit message 里分类列明后删除，整个 `contributors/` 目录移除。提交 `2f82148` 一共 111 个文件变更，+644 / -3625。

### 2. 优化贡献文档：把入口改成标准开源流程

- **重写贡献指南**：同步改写 `README.md` 和 `README-CN.md` 的贡献指南——以后不再接收「往个人文件夹里丢代码」，所有 PR 必须：先对应一个有效 Issue（Bug 写清版本/环境/最小复现，新功能写清场景和输入输出）；基于最新 `develop` 建分支；直接修改 `office/api`、`office/lib`、`skills/`、`tests/`；新增方法补 Skill 和 `SKILL.md`；PR 指向 `develop` 并关联 Issue（`Fixes #xxx`）。
- **Skill 索引同步**：`skills/README.md` 的索引同步更新到 86 个 Skill，不再和新代码对不上。

这一步的感觉很明显：**审 PR 是救火，改流程才是防火**。以前大家把代码交到 `contributors/`，看起来参与了，实际没进库；现在 Qoder 把历史代码该合的合、该删的删，再把提交规则写进 README，维护者不用再一个个解释「你的代码为什么用户用不到」。

### 3. 用 Qoder 维护项目 Wiki：给仓库配一份「活说明书」

这一段我觉得是 Qoder 被低估的用法：**维护 Wiki**。

python-office 本地 `.qoder/repowiki/zh/` 里有一份 Qoder 生成的 RepoWiki：`content/` 下有 **140 篇中文文档**，分成「项目概述 / 快速开始 / 核心概念 / 开发者指南 / API参考文档 / Skills系统 / 命令行接口 / 图形用户界面 / 示例教程 / 部署运维」；`meta/repowiki-metadata.json` 记着页面之间的引用关系和目录结构（元数据时间 2026-11-07）。

这次审 PR 就直接用上了：第二节里「对照上下文」查的 `.qoder/repowiki` 就是它——某个文件干什么、模块之间怎么调、对外 API 在哪，先翻 Wiki 再翻代码，比在终端里一个个 `grep` 省事得多。

![Qoder logo](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261223-qoder-logo.jpg)

*图：Qoder logo · 来源：[qoder.com：https://qoder.com/zh](https://qoder.com/zh)*

更实用的是它能跟着代码一起更新。这一轮 `contributors/` 没了、`office/lib/excel/` 多了 9 个工具、Skill 涨到 86 个，Wiki 里写的旧结构就跟不上代码了；让 Qoder 重新生成一遍，就能把文档拽回最新。对开源项目来说，**README 是门面，Wiki 才是说明书**——贡献者看不懂项目结构，才最容易把代码丢进一个没人用的目录。

（提醒一句：`.qoder/` 在仓库 `.gitignore` 里，这份 Wiki 是本地生成物，不随 git 提交，适合自己维护和审稿时查；想分享出去，可以挑重点同步到仓库 `wiki/` 目录或文档站。）

---

## 六、不好用的地方，我也一并写下来

> 我们不需要您说 Qoder 有多好，只需要您把真实用过的东西写下来，包括哪里不好用。这比任何宣传都有价值。

这段话是 Qoder 大使录取邮件的原文（2026-11-05），我也按它来写。Qoder 这轮的边界和做不到的事，摊开说。

**第一，CLI 这次没跑通。** 我本来想用 Qoder 的命令行版本做非交互审查，一条命令跑完一轮。本机 `qodercli` 版本 0.1.18，直接报错：

```markdown
Error: User not logged in. Please login using one of the following methods:
1. Run command: qodercli /login
2. Set QODER_PERSONAL_ACCESS_TOKEN environment variable
```

所以上面这一轮是在 Qoder 编辑器会话里完成的：拉数据、读 diff、开 worktree、跑测试，都是我在会话里让 Qoder 干的。想把它写进 CI 自动跑，得先登录或配好 token。Qoder 文档里确实写了 CLI 支持非交互模式，但「支持」和「你电脑上现在就能跑」是两回事。

**第二，没有 CI 兜底，AI 更得替人跑测试。** 这个仓库没有 workflows，15 个 PR 页面 checks 全空。#203 页面 0 条评论、0 条审查，所有验证只能本地来。默认的 `python3` 环境里也没装 PyPDF2 和 pytest，这次的行为测试是 mock 掉依赖用 `unittest` 跑的；真拿一个加密 PDF 做端到端验证，这轮没做。

**第三，大 PR 能审，但不能只看 diff 就下结论。** 15 个里有 #190（+2356 行）、#187（+901 行）、#195（+705 行）、#196（+598 行），这一轮 Qoder 也都处理了：#190、#195、#196 合并，#187 因修复点已被 #193 / #197 覆盖而关闭（并在评论里请作者今后直接针对 `office/lib/excel/SplitExcel.py` 提新 PR）。大 PR 冲突更多，必须连带跑相关 CLI/API 测试，不能只跑单个测试文件。

**第四，拍板的还是人。** Qoder 能给出依据、处理冲突、跑完测试，但「遗留模块值不值得修」「版本号该谁改」「要不要把某个 PR 打回去」，这些规矩在 diff 里查不到。这一轮它把 15 个 PR 的结论、冲突处理和关闭理由都列清楚了，最后由人确认规则、拍板收尾——省心不等于不用负责。

（Qoder 的版本、登录方式与相关权益，以官方最新说明为准。）

---

## 七、我现在「审 PR + 合并 + 收尾」的固定 6 步（附可复制指令）

整理成固定流程，来了新 PR 直接照着走：

1. **列清单**：`gh pr list --state open`，先看数量和规模。
2. **单独拉 diff**：`gh pr diff <编号>`，别一次看十个。
3. **对上下文**：改到哪个文件、有没有别的修复被它覆盖、配置有没有真正生效；项目结构直接查 `.qoder/repowiki`（本地已生成 140 篇中文文档）。
4. **开临时 worktree 跑测试**：应用 diff → 跑相关测试 → 删掉 worktree，不碰工作分支。
5. **给结论 + 依据**：可合并 / 需修改 / 先别动，写清哪条必改、哪条是建议；可以批量合并时，逐项处理冲突并补跑关联测试。
6. **收尾**：合完看仓库有没有历史债要顺手清（比如 `contributors/`）、贡献指南是否还指向旧流程、Wiki 和 Skill 索引要不要刷新，测试全绿再推送 `develop`。

第 4 步最重要，因为**没有测试的「看上去没问题」，等于没审**；第 6 步决定仓库是越维护越轻，还是越堆越重。

下面这段可以直接复制到 Qoder 里，把编号换成你想审的 PR（后面两步也可以一并交给它）：

```markdown
帮我审 python-office 的 PR #203：
1. 用 gh pr diff 203 拉取改动；
2. 对照 office/lib/pdf/add_watermark_service.py 和 .qoder/repowiki 里的项目说明，判断有没有回归风险、有没有漏掉场景；
3. 用 git worktree 建临时目录应用这个 PR，跑 tests/test_code/test_pdf_add_watermark_behavior.py，跑完删掉 worktree；
4. 按「结论 + 依据 + 必改项 + 建议项」写一段可以直接贴到 PR 评论区的中文意见，400 字以内；
5. 若结论是可合并，合并后补跑关联测试；再检查仓库里是否还有需要迁移或清理的旧目录，并同步 README 里的贡献流程；
6. 结构有变动的话，重新生成 .qoder/repowiki 里的项目 Wiki，保持文档和最新代码一致。
```

（提醒一句：临时目录路径换成你自己的，别直接改 develop。）

---

## 写在最后

15 个 PR 背后，是 10 位愿意花时间给别人的项目写代码、写测试的人。维护者最缺的往往不是代码，是有人帮他把关、把冲突解掉、把流程理顺、把文档跟上。

这次 Qoder 帮我省的是翻代码、对配置、跑测试、解冲突、清历史债、改贡献文档、维护 Wiki 的时间；没替我做的，是最后拍板的那一下。这两件事分清楚，用起来心里就有数：它像一个能自己跑完整套流程的协作者，而不是只会给建议的聊天框。

### 顺手说说：开源作者能申请的 $200 额度

如果你也是开源作者，Qoder 还有一项给开源维护者和活跃贡献者的福利——**开发者通行证 Ultra**。官方入口卡写的是：

> 面向开源维护者与活跃贡献者开放申请。通过后免费享 1 个月 Qoder Ultra（含 20,000 Credits，价值 $200），当前付费订阅用户获发 20,000 Credits 叠加资源包（3 个月有效）。

几句边界先摊开说：

- **是「申请」不是「领取」**：要提交申请、经过官方审核，能不能过、多久有结果，以官方审核和页面说明为准；
- **不是发 $200 现金**：$200 是官方给 20,000 Credits 标的价值，对应 1 个月 Ultra 使用权，别理解成直接打钱；
- **两条权益别混**：新申请的通行证是「1 个月 Qoder Ultra（含 20,000 Credits）」；已经是付费订阅的用户，走的是另一档「20,000 Credits 叠加资源包（3 个月有效）」；
- **我自己还没申请**：这一节不是亲历贴，申请条件、额度与有效期一律以官方页面为准；来给 python-office 提 PR 也不等于就能过审，别被这种说法带偏。

活动入口和官方说明放这儿：

> [Qoder 开源活动页：https://qoder.com/zh/open-source-activity](https://qoder.com/zh/open-source-activity)

> [Qoder 官方公告：https://forum.qoder.com/t/introducing-the-qoder-developer-pass-a-free-month-of-ultra-200-value-for-open-source-contributors/14328](https://forum.qoder.com/t/introducing-the-qoder-developer-pass-a-free-month-of-ultra-200-value-for-open-source-contributors/14328)

之前写过一篇更细的申请说明，入口条件、贡献标准都在里面：

> [Qoder免费用200美刀的Ultra，做开源就能申请：https://www.python4office.cn/qoder-open-source-ultra-20261218/](https://www.python4office.cn/qoder-open-source-ultra-20261218/)

说白了：**开源项目可以用 Qoder 来维护，开源作者也有机会申请 Qoder 的免费额度**——两件事都自己去看官方页面，别光听我说的。

你维护的仓库里，现在压着多少个没处理的 PR？评论区报个数。

仓库入口放这儿，欢迎来提 PR：

> [python-office：https://github.com/CoderWanFeng/python-office](https://github.com/CoderWanFeng/python-office)

**科技不高冷，AI很好用。**
我是晚枫，关注我，带你一起玩AI！

有自己开源项目的朋友，也可以去申请 **Qoder 开源贡献者通行证**（资格条件、权益和审核结果，以官方页面为准）：

> [Qoder 开源贡献者通行证活动页：https://qoder.com/zh/open-source-activity?utm_source=share](https://qoder.com/zh/open-source-activity?utm_source=share)

![Qoder 开源贡献者通行证活动页首屏：开源贡献者免费享 1 个月 Ultra，20,000 Credits，价值 $200，下方有立即申请和看看我符不符合](https://cdn.jsdelivr.net/gh/CoderWanFeng/img-cdn@master/261218-qoder-page-hero.jpg)

*图：Qoder 开源贡献者通行证活动页首屏（2026-12-18 截图）· 来源：[Qoder 开源贡献者通行证活动页：https://qoder.com/zh/open-source-activity?utm_source=share](https://qoder.com/zh/open-source-activity?utm_source=share)*

还没有自己的开源项目、想先参与一个的，也欢迎来我的 **python-office** 提 Issue 或 PR：

> [python-office 开源仓库：https://github.com/CoderWanFeng/python-office](https://github.com/CoderWanFeng/python-office)

---

### 参考链接

- [python-office 仓库：https://github.com/CoderWanFeng/python-office](https://github.com/CoderWanFeng/python-office)
- [python-office 官网：https://www.python-office.com/](https://www.python-office.com/)
- [PR #203：https://github.com/CoderWanFeng/python-office/pull/203](https://github.com/CoderWanFeng/python-office/pull/203)
- [PR #194：https://github.com/CoderWanFeng/python-office/pull/194](https://github.com/CoderWanFeng/python-office/pull/194)
- [PR #200：https://github.com/CoderWanFeng/python-office/pull/200](https://github.com/CoderWanFeng/python-office/pull/200)
- [PR #204：https://github.com/CoderWanFeng/python-office/pull/204](https://github.com/CoderWanFeng/python-office/pull/204)
- [本次清理 contributors 的提交：https://github.com/CoderWanFeng/python-office/commit/2f82148](https://github.com/CoderWanFeng/python-office/commit/2f82148)
- [Qoder 下载：https://qoder.com/activities?referral_code=KBTucUYJ8HAVile6OOmDmSUcnlQ4zfno](https://qoder.com/activities?referral_code=KBTucUYJ8HAVile6OOmDmSUcnlQ4zfno)
- [Qoder 官方文档：https://docs.qoder.cn/](https://docs.qoder.cn/)
- [Qoder 开源活动页：https://qoder.com/zh/open-source-activity](https://qoder.com/zh/open-source-activity)
- [Qoder 开发者通行证官方公告：https://forum.qoder.com/t/introducing-the-qoder-developer-pass-a-free-month-of-ultra-200-value-for-open-source-contributors/14328](https://forum.qoder.com/t/introducing-the-qoder-developer-pass-a-free-month-of-ultra-200-value-for-open-source-contributors/14328)
- [Qoder免费用200美刀的Ultra，做开源就能申请：https://www.python4office.cn/qoder-open-source-ultra-20261218/](https://www.python4office.cn/qoder-open-source-ultra-20261218/)

## 相关阅读

- [每月“白嫖”200 美元？Qoder 国际版 Ultra 免费用，亲测有效](https://mp.weixin.qq.com/s/A28lNyRugQEJrZ5Plyq-TQ)
- [千问大模型免费用了！Qoder 里 0 倍率，2 款模型白用](https://mp.weixin.qq.com/s/g0VlTgQUhWU4qh8C-nGClA)
- [阿里 Qoder 官宣 Ultimate 限时免费](https://mp.weixin.qq.com/s/J8rhzf7JW_42_BTJLJykOQ)
- [Qoder 免费用，价值 200 美元](https://mp.weixin.qq.com/s?__biz=MzUzNTc5NjA4NQ==&mid=2247507486&idx=1&sn=1a2bc3afa17cc9b1895ab36c886ed6d7&chksm=fbb086703e978a20c4139d4d3e02e97091e6068fd34ad52be5847e6cfcb068779129f107f2e8)
- [30讲AI视频+数字人实战课，零基础也能学](https://mp.weixin.qq.com/s/VoULSYCOVP_ftafJPLcGcQ)

*本文由[晚枫写作搭子skill：https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner](https://github.com/CoderWanFeng/wanfeng-skills/tree/main/skills/wanfeng-writing-partner)写作，标题、配图、结构、排版均由它完成。*
