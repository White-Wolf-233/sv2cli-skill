---
name: sv2cli-production
metadata:
  version: "1.0.0"
description: 用 sv2cli 处理 Synthesizer V Studio 2 工程。适用于查某个音的歌词和发音、改 SVP、填词分音、调声、检查起音或导出合唱分轨。
---

# 用 sv2cli 制作人声

先看用户要的是查询结果、改好的工程，还是能听的文件。查谱和编辑直接读写 SVP。渲染使用本机 VST3。需要 Studio 当前工程里的计算音素、音高或 Retake 时，再连编辑器。

## 快速定位

```sh
sv2cli inspect song.svp --select tracks.index,tracks.name,tracks.notes
sv2cli notes song.svp --track T --lyric 重 --context 1 --pronunciation
sv2cli notes song.svp --track T --group 0 --note 12 --fields bar,beat,lyrics,phonemes,reading,readingSource --table
```

- 按字查用 `--lyric`，按原谱查用 `--start bar:8 --end bar:10`。轨号从 `#1` 开始，离线组和组内音符从 0 开始。重复引用用 `referenceID,uuid` 区分。
- `phonemes` 是工程显式音素。`estimate` 是普通话词典推测，`literal` 是原文。要回答“引擎算出了什么”，读取联机的 `computed` 和 `ready`。见[发音与精简输出](references/queries.md)。
- 优先让命令筛选，再读结果。`--fields … --table` 选音符列，`--select` 选 JSON 路径，`recipe-schema --op notes.update` 查单个操作。只查一个字时到这里就可以结束。

## 改工程和导出

1. 用 `notes` 或 `groups` 确认要改的轨、组和时间范围。音色和混音用 `--score-lock`。改音符、词或音素用 `--allow-score-changes`，核对目标范围的差异。按要求另存或原位覆盖，原位保存后记下备份路径。
2. 新填词按原谱建立独立逐音计划，核对各段和续唱。渲染前检查重叠、声库和静音状态。拿不准的咬字和音色先听短样。
3. 单次直接 `render --summary`。连续调教先查 `worker status`，按需 `worker start`，完成后关闭自己启动的 worker。已有会话留给原来的使用者。换参数前保留可比较的基准。
4. 交付时给出实际文件路径。把谱面检查、波形测量和听感分开，按用户关心的问题报告结果。出现故障先看现有日志和 WAV，保留失败样本。

## 按任务选读

| 需要处理的事 | 参考 |
|---|---|
| 安装、旧版命令、宿主缺失 | [使用入口](references/official-usage.md)、[运行环境](references/runtime-setup.md) |
| 换库、声部音色、配方、常驻渲染 | [编辑和渲染](references/edit-and-render.md) |
| 分段填词、咬字、续唱 | [逐音歌词计划](references/lyrics-and-syllables.md) |
| 练习分轨、失败续跑、版本试听 | [分轨交付](references/delivery.md)、[试听和反馈](references/feedback-loop.md) |
| 延迟、起收音、力度和响度 | [时序与表达](references/timing-and-expression.md)、[响度](references/loudness.md) |
| MIDI、短音、滑音、音程 | [MIDI 与音高](references/midi-and-pitch.md)、[乐理](references/music-theory.md) |
| 写歌、全曲结构、动机出现次数和最大间隔 | [歌词与押韵](references/rhyme-and-lyrics.md)、[曲式](references/song-structure.md)、[动机记录](references/motif-tracking.md) |
| 全谱文本和模板 | [文本导出](references/full-score-text.md)、[素材](references/sample-library.md) |
