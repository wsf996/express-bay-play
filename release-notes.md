**[直接开一局](https://wsf996.github.io/express-bay-play/)** · [操作与存档指南](https://github.com/wsf996/express-bay-play#readme) · [反馈问题](https://github.com/wsf996/express-bay-play/issues/new?template=bug.yml)

桥头有两条路。左转送掉八件快递，右转抢金箱冲向摩天轮。倒计时就能按住 A 或 D 选方向，最后 15 秒送达得双倍分。

## 选择版本

| 下载 | 怎么开始 | SHA-256 |
| --- | --- | --- |
| [Windows x64 安装版](https://github.com/wsf996/express-bay-play/releases/download/v2.1.0-rc.1/express-bay-win-x64-setup-v2.1.0-rc.1.exe) | 打开 EXE，按提示安装，从开始菜单启动 | [校验值](https://github.com/wsf996/express-bay-play/releases/download/v2.1.0-rc.1/express-bay-win-x64-setup-v2.1.0-rc.1.exe.sha256) |
| [Windows x64 便携版](https://github.com/wsf996/express-bay-play/releases/download/v2.1.0-rc.1/express-bay-win-x64-portable-v2.1.0-rc.1.zip) | 完整解压至新文件夹，双击 `ExpressBay.exe` | [校验值](https://github.com/wsf996/express-bay-play/releases/download/v2.1.0-rc.1/express-bay-win-x64-portable-v2.1.0-rc.1.zip.sha256) |
| [离线网页包](https://github.com/wsf996/express-bay-play/releases/download/v2.1.0-rc.1/express-bay-play-v2.1.0-rc.1.zip) | 解压后用支持 WebGL 2 的 Chrome 或 Edge 打开 `index.html` | [校验值](https://github.com/wsf996/express-bay-play/releases/download/v2.1.0-rc.1/express-bay-play-v2.1.0-rc.1.zip.sha256) |

> **公开测试版，程序内显示 2.1.0。** Windows 两包未签名，完整安装与便携版验收尚未结束。便携版复测曾在结算前暂停并关闭。请先备份存档，在 PowerShell 中用 `Get-FileHash -Algorithm SHA256 -LiteralPath '下载文件的完整路径'` 对照校验值。保留系统防护，摘要不符或系统阻止时请勿运行。

## 和朋友一起玩

- 网页试玩与离线网页包提供单机内容。打开「车库 → 技能模组」选择配装，进入技能派送后按 Q 发动技能。
- 在 Windows 的「多人派送」选「本机试玩」或「创建局域网房间」。在可信网络中，让朋友用浏览器打开房主电脑显示的地址，再输入房间码。可玩竞速、合作和同服匹配。房主退出会关服。
- 公开网页不提供公网匹配服务。本次没有 Android 安装包。

## 保留进度

安装版与便携版共用当前 Windows 用户的游戏档案。网页与桌面进度分开保存。换版本前请在「？ → 存档管理」导出 JSON，保留旧版备份。新存档不能导回旧版，车影不随 JSON 迁移。切换窗口后单机会暂停，回到游戏点「继续派送」再按方向键。

[上一个公开版 v1.6.1](https://github.com/wsf996/express-bay-play/releases/tag/v1.6.1) · [第三方许可](https://github.com/wsf996/express-bay-play/blob/v2.1.0-rc.1/THIRD_PARTY_NOTICES.md)

**English** · Public preview with Chinese menus. The browser edition is single-player. Use the Windows client to host local multiplayer. The unsigned Windows builds are still under evaluation. Back up your save before upgrading and keep system protections enabled.
