# AeroGuard · 御航

无人机通信与导航安全研究及自由作品赛工程。当前为 V0.1 联调骨架，示例为合成数据，不代表模型结果。

在根目录执行 `python -m unittest discover -s tests` 验证样例。只需要 Python 3.9+。

|目录|负责人|首周验收|
|---|---|---|
|simulation|物联网工程|导出一段带时间戳的 PX4 仿真日志|
|backend|软件工程|读取样例，保存、查询、推送同一航次|
|frontend|数字媒体技术|按时间回放高度曲线，缺测显示为空|
|research|通信工程|核查 PCAD 数据与划分，保留首轮日志|

共同目标是用同一份仿真日志完成端到端回放。参见 [接口约定](shared/README.md) 和 [实验约定](docs/experiments.md)。

从 main 建立短期任务分支，提交 PR 时说明运行方式、验证结果及开源依赖来源。不要提交原始飞行记录、密码、密钥或权重。

## 从零开始

先接受私有仓库邀请，安装 [Git](https://git-scm.com/downloads)、[Python](https://www.python.org/downloads/) 和编辑器。用自己的 GitHub 账号登录。下面以 Windows PowerShell 为例，进入希望存放代码的文件夹后执行一次。

```powershell
git clone https://github.com/weiyexiang897-cyber/AeroGuard.git
cd AeroGuard
python -m unittest discover -s tests
```

看到 OK 后，打开自己的任务卡，复制对应的建分支命令。若 Windows 只有 py 命令，可用 py -3 替换 python。

|角色|任务卡|首次建立分支|
|---|---|---|
|通信工程|[数据与基线](../../issues/2)|`git switch -c research/week1`|
|物联网工程|[仿真采集](../../issues/3)|`git switch -c simulation/week1`|
|软件工程|[接口存储](../../issues/1)|`git switch -c backend/week1`|
|数字媒体技术|[回放页面](../../issues/4)|`git switch -c frontend/week1`|

### 第一次提交

在自己的目录下写一份 quickstart.md，写明系统版本、测试结果和本周目标。下面以软件工程为例，其他成员将 backend 换成自己的目录名。

```powershell
git status
git add backend/quickstart.md
git diff --cached
git commit -m "记录本地环境与首周目标"
git push -u origin HEAD
```

在 GitHub 打开 Compare & pull request，目标分支选 main。填写对应 Issue 编号、验证命令及实际输出。仿真与后端互审，科研与前端互审。遇到问题在任务卡附上脱敏报错与复现步骤。

### 联调约定

第 3 天用 [demo.jsonl](shared/sample_data/demo.jsonl) 确定格式。后端提供 GET /flights/demo/samples，按时间升序返回 JSON 数组。第 7 天从导入到回放验证同一批记录，刷新后能重新读取，重复导入不翻倍。未接入模型时显示“未评估”。

第 2 周用 PX4 日志替换样例。第 4 周断网重启演示，核对航次、条数、首末时间和缺失值。数据来源与播放方式分别标明。科研方向未定时，先保留通用接口。
