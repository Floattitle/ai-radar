# 开工前准备清单（第 0 步）

目标：在 2027-01-18 之前把环境弄好，大约 1.5–2 小时。以下步骤均在 Windows 上完成。

## 1. 安装 Python（约 15 分钟）

1. 打开 https://www.python.org/downloads/ ，下载最新 Python 3.12+ 的 Windows 安装包
2. 安装时**务必勾选底部的 "Add python.exe to PATH"**
3. 验证：打开 PowerShell，输入

   ```powershell
   python --version
   pip --version
   ```

   能看到版本号即成功

## 2. 安装 VS Code（可选，约 10 分钟）

- 下载 https://code.visualstudio.com/ ，安装后装一个 Python 扩展即可

## 3. 配置 git 身份（约 5 分钟）

```powershell
git config --global user.name "Floattitle"
git config --global user.email "304226197+Floattitle@users.noreply.github.com"
```

## 4. 克隆仓库并跑起来（约 15 分钟）

```powershell
git clone https://github.com/Floattitle/ai-radar.git
cd ai-radar
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python radar.py
```

第一次运行会看到「还没有实现：请完成 build_query()」，这是正常的——说明环境通了，代码还没写。

## 5. （可选）GitHub Token

第 1 周不带 token 也能跑，只是 GitHub API 限额较低（搜索 10 次/小时）。想更顺滑可以先准备：

1. 打开 https://github.com/settings/tokens/new?scopes=public_repo&description=ai-radar
2. 生成后复制，在 PowerShell 里临时设置：

   ```powershell
   $env:GITHUB_TOKEN = "ghp_你的token"
   ```

3. 不要写进代码、不要提交到仓库

## 完成标志

- [ ] `python --version` 显示 3.11+
- [ ] `git clone` 成功，目录里有 `radar.py`
- [ ] `python radar.py` 输出「还没有实现」而不是一堆报错

遇到任何一步卡住，把**完整报错**贴给助手。
