# FrameSkipping

简体中文 · [English](README.en.md)

## 简介

从图像和蒙版序列中选帧、跳帧或截取片段。

**主要功能**

- 按起止帧选取图像和蒙版序列
- 支持跳过开头指定数量的帧
- 单独输出选中图像的帧数

<a name="catalog"></a>

[查看全部 7 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>同步截取画面与蒙版</summary>

让图像与蒙版使用相同的起止帧，分别截取一小段连续画面。逐帧预览边缘是否对齐，确认选帧规则后再处理完整序列。

相关节点　[Frame Selector](docs-cn/ports-01.md#node-1) · [Mask Selector](docs-cn/ports-01.md#node-2)

![同步截取画面与蒙版](docs-cn/art/workflow.svg)

![Frame Selector 接线图](docs-cn/art/node-001.svg)

</details>

<details>
<summary>按区间选帧</summary>

从 `4` 帧图像中选取索引区间 `[1, 3)`，预览选中帧数。

示例节点　[Frame Selector](docs-cn/ports-01.md#node-1)

![按区间选帧](docs-cn/art/node-001.svg)

</details>

## ComfyUI 工作流

[按区间选帧 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/035-select-frames.json)

预览文本应包含 `2`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-frameskipping-offline@1.0.7 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Frame Selector`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-frameskipping-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-FrameSkipping](https://github.com/baicai99/ComfyUI-FrameSkipping.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`7` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
