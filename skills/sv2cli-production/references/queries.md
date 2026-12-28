# 查一个音怎么唱

先确定声部和位置。音符常存成拼音或续音符，按汉字搜不到时改按小节或时间查。

```sh
sv2cli notes song.svp --track T --lyric 重 --context 1 --pronunciation
sv2cli notes song.svp --track T --start bar:70 --end bar:72 --fields group,note,bar,beat,lyrics,phonemes,reading,readingSource --table
sv2cli notes song.svp --track T --group 0 --note 12 --fields singer,language,phoneset,lyrics,phonemes,referenceID,uuid --table
```

`--lyric` 匹配整个音符的歌词，重复传入表示任选其一。`--context 1` 带上同组的前后各一个音，`match` 标明命中行。时间筛选取和指定区间重叠的音符，`--limit` 和 `--offset` 在筛选后生效。`total` 包含上下文。即使只看一个音，拼音估读仍会参考同组相连的汉字。

| 结果 | 可以怎样回答 |
|---|---|
| `override` | “工程手填的音素是 …”，同时核对 `phoneset` |
| `literal` | “歌词栏写的是 …”，可能是拼音、外语或记号 |
| `estimate` | “按上下文推测读 …”，别把拼音当成引擎音素 |
| `continuation` | “这个音延续前一个字”，向前找起字音 |
| `unknown` | 给出位置和缺失字段，必要时查 Studio |

`reading` 只对单个汉字做普通话估读。缺少 `pypinyin` 时用 `--fields lyrics,phonemes` 仍可查工程。用户问实际听起来怎样时，结合该轨对应的音频判断。

## Studio 计算音素

仅在需要实际计算结果时使用联机桥。确认当前工程和目标组。`studio` 是示例会话名，按本机安装情况替换。

```sh
sv2cli live call --session studio --method project.summary --select result.file,result.tracks.name
sv2cli live call --session studio --method notes.pronunciation --args '{"track":1,"group":1}' --note 1 --pronunciation
```

联机索引从 1 开始。用歌词、绝对时间和音高复核位置。`ready=false` 时还没有可靠的逐音映射，等计算完成再查。`ready=true` 时，`computed` 是本次 Studio 返回的音素。联机状态可能比磁盘工程新。

首次联机运行 `sv2cli live install --session studio`，在 Studio 重新扫描脚本并启动 sv2cli bridge。只读文件查询不需要安装桥。

## 少读 JSON

```sh
sv2cli inspect song.svp --select tracks.name,tracks.notes
sv2cli preflight song.svp --select valid,overlapCount,shortNotes
sv2cli recipe-schema --op voice.set --op notes.update --compact
sv2cli notes song.svp --fields note,lyrics,attr.dF0VbrMod --table --limit 15
```

`--select` 在每个数组元素上保留指定字段，缺失键会返回 `null`。失败的校验会保留原报告。`--fields` 还能决定 `notes -o` 文件内容。要保存完整报告并只读摘要，可用 `preflight -o preflight.json --select valid,shortNotes,overlapCount`。`--compact` 只去掉格式空白。
