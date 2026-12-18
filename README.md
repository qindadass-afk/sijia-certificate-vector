# sijia合格证矢量skill

把产品合格证 PDF 或图片重排为可编辑矢量稿。保留原尺寸，按字段整理文字，核对条码并导出高清预览。

[下载最新安装包（含字体）](https://github.com/qindadass-afk/sijia-certificate-vector/releases/latest/download/sijia-certificate-vector.zip) · [查看发布记录](https://github.com/qindadass-afk/sijia-certificate-vector/releases) · [反馈问题](https://github.com/qindadass-afk/sijia-certificate-vector/issues)

## 安装

1. 解压安装包，将整个 `sijia-certificate-vector` 文件夹放入 `~/.codex/skills/`。Windows 默认目录是 `%USERPROFILE%\.codex\skills\`。
2. 确认技能文件夹第一层有 `SKILL.md`，重启 Codex。
3. 附上自己的合格证，输入「用 $sijia-certificate-vector 把这份合格证转成可编辑矢量文件」。

原生 AI 制作和复核需要 Illustrator。脚本能直接读取随包字体，桌面编辑器可能需要先安装字体。字体许可见 [OFL.txt](assets/fonts/OFL.txt)。样版仅供对照，请核实每款产品的资料和条码。

## 更新与贡献

- 下载版可先备份本地改动，再用最新安装包替换同名技能文件夹，重启 Codex。
- 如需跟随主分支更新，可在技能目录下运行 `git clone https://github.com/qindadass-afk/sijia-certificate-vector.git`。之后进入克隆的仓库，运行 `git pull --ff-only` 并重启 Codex。
- 欢迎 Fork 仓库，在自己的分支修改并发起 Pull Request。提交前请移除私人资料和未经授权的产品文件。
