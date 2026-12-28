# 编辑和渲染

## 只改指定的内容

```sh
sv2cli validate song.svp --select valid
sv2cli recipe-schema --op voice.set --compact
sv2cli edit song.svp --recipe mix.json --score-lock --dry-run -o take.svp
sv2cli edit song.svp --recipe mix.json --score-lock -o take.svp --select output
sv2cli diff song.svp take.svp --summary
```

`mix.json` 是操作数组。先确认轨名，避免省略 `tracks` 后改到全部声部。

```json
[{"op":"voice.set","tracks":["B"],"values":{"paramGender":0.12}}]
```

保留旋律、节奏和歌词时用 `--score-lock`。改歌词、音素、起点或时值时用 `--allow-score-changes`，核对差异是否局限在目标音。重复组先查 `referenceID` 和 `uuid`，单次修改用 `references` 和 `uuids` 选择。原位保存用 `--in-place`，返回 `backup` 和 `output`。源文件在编辑期间发生变化时，重新读入并检查冲突。

## 换库与局部音色

`voices` 列出的缓存只能帮忙找声库。核对实际数据库名称、版本、语言、音素集和组覆盖设置。换库后检查旧组是否仍引用原声库。`paramToneShift` 的单位为音分。调整共鸣、张力和气声时保留用户已选定的旋律和音高。

用户认可整体音色、只想处理一句里的气泡音时，保留认可的工程和音频作 A 版。核对低音区、句尾、声库模式、削波和混音掩蔽。只改相关轨和乐句，导出 B 版，在同一时段、相近响度下复听。记下气泡音、咬字和连唱各有什么变化。定稿时让合排使用同一版声部。

## 一次渲染或连续试听

```sh
sv2cli preflight take.svp --select valid,overlapCount,shortNotes
sv2cli render take.svp --track B -o bass.wav --summary
```

单次直接渲染。反复调声或导出多个声部时，先 `sv2cli worker status`。若显示 `stopped`，可以在本次任务内管理会话。

```sh
sv2cli worker start
sv2cli render a.svp --track B -o bass-a.wav --summary
sv2cli render b.svp --track B -o bass-b.wav --summary
sv2cli worker stop
```

用清理步骤保证出错也能关闭自己开的会话。已有会话按配置复用，若需要独立运行用 `render --cold`。遇到 `worker_busy` 先看任务状态。一个配置同一时间接受一个请求。

`workerPID` 和 `workerReused` 说明进程复用情况。每次任务重新建处理器、设置播放头、预热和回读谱面，避免旧播放状态影响新起音。默认预热 15 秒。`render` 处理完整工程时间轴，查谱的 `--start/--end` 不能用来裁渲染范围。

每个确定的输入和配置执行一次渲染。失败时保留原始 WAV 和日志，查明原因后再开始新任务。短样、正式版、修改后复听分别保存。验收看[交付与续跑](delivery.md)和[起音测量](timing-and-expression.md)。
