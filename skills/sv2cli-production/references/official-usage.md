# 选用本机 CLI

已有可用的命令就直接使用。遇到选项缺失、换了 Python 或第一次在新机器渲染时，查正在运行的副本。

```sh
sv2cli --version
sv2cli doctor
sv2cli notes --help
```

看 `doctor` 中的 `pythonExecutable`、`packagePath` 和 `configPath`。便携包可能用 `.\sv2cli.cmd`，虚拟环境可能用 `.\.venv\Scripts\sv2cli.exe`。同一开发版本可能对应不同提交，按实际帮助确认功能。旧版缺 `--select` 时用 `--compact` 或把报告写入文件后读取指定字段。缺 `worker` 时可照常使用一次性渲染。

| 手里的材料 | 从哪里开始 |
|---|---|
| 已有 SVP | 用 [notes](queries.md) 定位。准备编辑时查 `validate`，准备导出时查 `preflight` |
| MIDI | `sv2cli convert midi-in score.mid --polyphony split --lyric-default la -o voices.svp`，核对声部分配和原有歌词 |
| PDF 或 MusicXML | 从对应乐谱取得并核对 MIDI 或 SVP，保留页码、小节、分声部和连线信息 |
| 已有 WAV | 用 `coverage-check` 查漏声，`entry-check` 查首个起音，`timing-check` 查分句时间 |
| 一句反复试唱 | 选取上下文完整的测试工程，见[常驻渲染](edit-and-render.md) |

`--polyphony split` 会把重叠音分到不同轨。`--top-voice` 取最高音，`--truncate-overlaps` 会缩短重叠音。选择转换方法前确认哪些声部和时值要保留。

原生渲染需要乐器插件、已激活的声库、NumPy 和匹配的宿主。`renderReadyToAttempt` 反映依赖是否就绪。宿主缺失见[运行环境](runtime-setup.md)。
