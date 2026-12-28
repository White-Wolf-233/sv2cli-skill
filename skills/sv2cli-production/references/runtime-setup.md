# 运行环境

查 `sv2cli doctor`。若本机技能目录提供 `references/local-entry.md`，其中记录了此机器常用的 Python、仓库和桥接会话，以本次 `doctor` 的输出为准。

- `pluginExists=false` 时核对安装的 SynthV Studio 2 乐器插件和当前配置。`SV2CLI_PLUGIN` 可以临时指定路径。
- `nativeHostExists=false` 时查当前配置文件旁的 `native/`、源码目录 `native/` 或 `native/build/Release/`、便携包的 `runtime/`。Windows 用 `sv2cli_transport.dll`，macOS 用 `libsv2cli_transport.dylib`。
- `worker start` 报宿主版本不支持时，查 `nativeHost` 指向的实际文件。旧版 ABI 1 可能只能冷启动。Windows x64 优先使用与 CLI 配套的预编译 DLL。
- NumPy、拼音或 MIDI 依赖缺失时，使用 `doctor.pythonExecutable` 指向的 Python 安装所需扩展。

在 CLI 源码目录临时指定宿主的 PowerShell 示例。

```powershell
$env:SV2CLI_NATIVE_HOST = (Resolve-Path .\native\sv2cli_transport.dll).Path
sv2cli doctor
```

仅需当前任务时，保持进程级配置。需要长期配置时，保存 `profiles.<名称>.native_host` 的绝对路径，保留配置里的其他字段。替换宿主前先结束自己启动的旧会话，随后核对 `doctor` 返回的路径和短样结果。

新版宿主省去了插件编辑器初始化。若还出现更新对话框，先确认实际加载的 DLL 版本和窗口所属进程。不要改动用户的 Studio 设置或代替用户决定下载更新。
