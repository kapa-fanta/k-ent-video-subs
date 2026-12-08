# 韩娱视频字幕 · v1.2.0

给韩娱视频制作简体中文硬字幕：保留原声与韩文，逐条匹配花字样式。同一句对白已由画面字幕表达时，只译一次；没有对应画面字幕的对白仍按原声补译。

## 使用
将仓库克隆到 Hermes 当前配置的 `skills/media/k-ent-video-subs` 目录，在新会话中指定「韩娱视频字幕」及已获授权的视频。详细流程和验收标准见 [SKILL.md](SKILL.md)。

## 渲染参考
`scripts/style_hard.py` 将花字与对白一起烧录；`scripts/style_v3.py` 是早期花字方案。两者仅示范 720p、五条花字、约 10 秒的排版，不是一键整片翻译器。运行前请复制脚本到独立工作目录，并在同目录准备 `source.mp4`、`dialogue.zh.srt` 和 `timings.json`（含五个对象的数组，每项有零基、含端点的 `start` 和 `end` 帧号）。换片须先修改示例译文、坐标、样式和片长。已有同名输出会被覆盖。

环境：Windows、Python、Pillow、带 libass 的 FFmpeg 和相应中文字体。准备好素材后运行 `python style_hard.py`。仓库不分发视频或字体。
