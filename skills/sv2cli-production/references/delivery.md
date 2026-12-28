# 交付与续跑

## 导出分轨

```sh
sv2cli render take.svp --stems -o stems --sample-rate 48000 --bit-depth 24 --summary
sv2cli job-status stems --select status,completed,total,skipped,error
```

按用户要求列出独立声部和版本。S1、S2 等分唱声部各自保留同唱段。只有部分段落分声部时，检查分叉处和重新合唱处的歌词、延音和起点。同谱声部按交付要求处理。

`stems/manifest.json` 映射轨号、名字和文件。查看 `skipped` 中的空轨、静音轨和关闭渲染的轨。WAV 从工程原点起，已包括各轨的增益、声像和效果。合排时只加一次伴奏，保留声部平衡。若用户需要干声，先检查效果是否已关闭。

读回音频检查格式、长度、峰值、异常静音和覆盖范围。关注起音时看独立声部的 `entryTiming`。首声偏早可能来自辅音或吸气，先辨明测量点。首声和全曲逐字对齐是两种检查。需要 MP3 或 FLAC 时，转换后再核对最终文件。

## 处理中断

用 `job-status` 查已完成任务和错误，按 manifest 的 `work` 定位 `worker.log`、`coverage.json` 和 `entry-timing.json`。总任务失败时，保留已经完成的声部。

```sh
sv2cli render take.svp --stems -o stems --sample-rate 48000 --bit-depth 24 --summary --resume
```

使用原工程、原参数和相同的冷启动或常驻模式。若常驻进程因错误已退出，先查日志，再按需重开。`reused` 标记校验后沿用的旧文件，`workerReused` 标记本次任务复用进程。配置、DLL 或工程改变时改用新输出目录。声库文件更新后也用新目录，避免复用旧声音。

联机 Retake 修改 Studio 内存。若请求超时，先检查当前状态再决定是否继续。需要离线渲染该版本时确认改动已保存。
