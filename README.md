# FrameSkipping

从图像和蒙版序列中选帧、跳帧或截取片段。先取少量代表帧试跑工作流，再将相同的帧选择规则用于对应蒙版，便于检查画面是否对齐。

[节点索引](#catalog)　·　[示例工作流 ↗](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/035-select-frames.json)　·　[打包说明](PACKAGING.md)　·　[许可协议](LICENSE)　·　[原版说明](#original)

## 使用示例

```mermaid
flowchart LR
    A["载入画面与蒙版"] --> B["指定起止帧"] --> C["分别截取相同区间"] --> D["逐帧检查对齐"]
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style C fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style D fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

## 安装与定位

接口参考版本 **1.0.7**　·　**7** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

在已配置对应 Registry 的 ComfyUI 环境中，使用以下命令安装指定版本。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-frameskipping-offline@1.0.7 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Frame Selector**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。蓝色表示必填项，橙色表示可选项，绿色表示输出。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Frame Selector](docs-cn/ports-01.md#node-1) | `FrameSelector` | 4 / 0 | `IMAGE` · `INT` |
| [Mask Selector](docs-cn/ports-01.md#node-2) | `MaskSelector` | 4 / 0 | `MASK` |
| [Int Operations](docs-cn/ports-01.md#node-3) | `IntOperationsNode` | 3 / 0 | `INT` |
| [Mask Frame Skipping](docs-cn/ports-01.md#node-4) | `MaskFrameSkipping` | 2 / 0 | `MASK` |
| [Mask Generator](docs-cn/ports-01.md#node-5) | `MaskGenerator` | 4 / 0 | `MASK` |
| [Frame Skipping](docs-cn/ports-01.md#node-6) | `FrameSkipping` | 2 / 0 | `IMAGE` |
| [Frame Truncating](docs-cn/ports-01.md#node-7) | `FrameTruncating` | 2 / 0 | `IMAGE` |

<a name="original"></a>

## 原版说明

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
