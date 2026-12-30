# 上传到 GitHub 前

本目录是可直接初始化为 Git 仓库的内容，不依赖本机绝对路径。建议仓库名：`luminol-s5-plugin-overlays`（描述：非官方 Luminol c954 插件适配、修复与来源归档）。

## 上传前检查

1. 运行 `python scripts/verify_manifest.py`，应显示全部文件通过。
2. 不要把本地工作区的备份、整卡 `MODS`、相机 KV（`S5_UD_A/B.BIN`）、EEPROM dump、日志、照片/视频或固件镜像加入仓库。本目录已刻意只保留公开源码/通用二进制/文档。
3. 保留 `LICENSE` 与 `THIRD_PARTY_NOTICES.md`。说明这是非官方、按来源/验证状态分层的整理，不把他人 PR 源码说成原创。
4. 仓库默认分支建议 `main`，首次可公开 README 的“先看这里”表与风险提示；发布 Release 可附交付 zip，但不要附用户设备数据。

## 上传步骤（任选）

**GitHub Desktop / 网页 Upload files**：解压交付 zip，选本目录为仓库根，Add existing repository，首次 commit 后 Publish repository；不要把父目录一起拖进去。

**Git 命令行（若已安装并登录）**：

```bash
cd luminol-s5-plugin-overlays-20261230
git init -b main
git add .
git commit -m "Initial release: curated Luminol S5 c954 plugin overlays"
# 在 GitHub 新建空仓库后再添加 remote 并 push；不要把凭据写入仓库。
```

本包在交付环境中没有可用 Git/GitHub CLI，也没有执行任何 push 或公开操作；由你确认账户、仓库名与可见性后上传。
