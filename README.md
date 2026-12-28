# Wvd-Hook-Monitor

Wizdary（Wizardry Variants Daphne）钓鱼上钩监视工具。

虚拟一只 DualShock 4，捕获游戏发出的手柄震动；检测到「上钩」特征时界面变绿并可选提示音。

**仓库：** https://github.com/XXGG15/Wvd-Hook-Monitor

## 功能

- 虚拟 DS4 手柄（需 ViGEmBus）
- 上钩检测：大马达与小马达同时 0→255
- 未震动：黑底「等待鱼儿上钩...」
- 检测到震动：绿底「有鱼儿咬钩！」（约 3 秒）
- 右上角「提示音」开关（状态保存在 `wizdary_settings.txt`）
- 首次启动弹出使用说明

## 系统要求

1. Windows 10 / 11
2. [ViGEmBus 1.22.0](https://github.com/nefarius/ViGEmBus/releases/tag/v1.22.0)  
   安装后在设备管理器中应能看到：`Nefarius Virtual Gamepad Emulation Bus`

## 使用方法

1. 安装 ViGEmBus
2. 运行程序（exe，或 `python rumble_pad_monitor.py` / `run.bat`）
3. 点击「插入手柄」
4. 启动游戏（建议在 Steam 中启用相关手柄/Steam 输入）
5. 钓鱼时关注窗口颜色与可选提示音

## 从源码运行

```bat
pip install -r requirements.txt
python rumble_pad_monitor.py
```

或双击 `run.bat`（无控制台，依赖本机 Python）。

## 打包 exe

```bat
build_exe.bat
```

生成：`dist\WizdaryHookMonitor_v1.0.exe`

## 无责审言

1. 如果你使用该监控软件，游戏账号出现任何问题，如封号、无法启动、被判定为作弊软件，我不会承担任何责任
2. 如果你安装该监控软件的前置时，下载了任何带木马的前置程序，对电脑造成了任何可逆/不可逆的伤害，我不会承担任何责任

## 交流

加入 WvD 巫术 daphne 群：`922497356`，获取应用最新版本。

## 依赖与许可

- 本项目：MIT（见 `LICENSE`）
- [vgamepad](https://github.com/yannbouteiller/vgamepad)
- [ViGEmBus](https://github.com/nefarius/ViGEmBus)（请从官方 Releases 安装，勿从不明来源下载）
- 开发协助：Grok (xAI)
- 依赖：[vgamepad](https://github.com/yannbouteiller/vgamepad)、[ViGEmBus](https://github.com/nefarius/ViGEmBus)
