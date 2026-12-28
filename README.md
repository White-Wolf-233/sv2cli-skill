# sv2cli-production

让 Agent 用 [sv2cli](https://github.com/White-Wolf-233/sv2cli) 处理 Synthesizer V Studio 2 工程。可以从一句话开始。

> 看一下男高第 70 小节的“重”怎么读，先别改工程。

> 低声部进副歌后被盖住了。保留现在的音色，调一下主唱和伴唱的相对音量，导出一版给我听。

> 把分唱的声部各导出一条完整练习轨，同唱段也要保留。

## 安装

[下载 v1.0.0](https://github.com/White-Wolf-233/sv2cli-skill/releases/tag/v1.0.0) 后，解压得到 `sv2cli-production` 文件夹。此版配套 [sv2cli v1.0.0](https://github.com/White-Wolf-233/sv2cli/releases/tag/v1.0.0)。

先安装 CLI。下面的命令包含渲染、音频分析、MIDI 和普通话拼音查询依赖。

```sh
git clone --branch v1.0.0 https://github.com/White-Wolf-233/sv2cli.git
cd sv2cli
python -m pip install -e ".[render,audio,midi,reading]"
sv2cli doctor
```

把本仓库的 [skills/sv2cli-production](skills/sv2cli-production) 目录安装到 Agent 的技能目录。Codex 默认使用 `~/.codex/skills/sv2cli-production`。更新时保留本机自定义的 `references/local-entry.md`。

查谱只读 SVP。合成需要已激活的声库、VST3 乐器插件和原生宿主。Windows x64 可以使用 CLI 仓库附带的 DLL。需要引擎计算的音素时，在 Studio 中运行联机桥。

## 使用

在任务里提到 `$sv2cli-production` 即可指定技能。Agent 根据需要查阅[发音和字段](skills/sv2cli-production/references/queries.md)、[填词分音](skills/sv2cli-production/references/lyrics-and-syllables.md)、[编辑和渲染](skills/sv2cli-production/references/edit-and-render.md)或[分轨交付](skills/sv2cli-production/references/delivery.md)。

## 开发检查

```sh
python tests/smoke.py
python tests/helpers_smoke.py
```

测试覆盖示例配方、备份、锁谱、逐音计划、时序和辅助脚本。真机渲染记录见 [CLI 验证文档](https://github.com/White-Wolf-233/sv2cli/blob/main/docs/validation.md)。

MIT License
