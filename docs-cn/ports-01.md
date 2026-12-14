# ComfyUI-FrameSkipping · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Frame Selector](#node-1) | `FrameSelector` | 4 / 0 | `IMAGE` · `INT` |
| [Mask Selector](#node-2) | `MaskSelector` | 4 / 0 | `MASK` |
| [Int Operations](#node-3) | `IntOperationsNode` | 3 / 0 | `INT` |
| [Mask Frame Skipping](#node-4) | `MaskFrameSkipping` | 2 / 0 | `MASK` |
| [Mask Generator](#node-5) | `MaskGenerator` | 4 / 0 | `MASK` |
| [Frame Skipping](#node-6) | `FrameSkipping` | 2 / 0 | `IMAGE` |
| [Frame Truncating](#node-7) | `FrameTruncating` | 2 / 0 | `IMAGE` |

<a name="node-1"></a>

### Frame Selector

工作流标识 `FrameSelector`　·　菜单 `baicai`

```mermaid
flowchart LR
    N["Frame Selector"]
    A["start_frame · INT<br/>end_frame · INT<br/>images · IMAGE<br/>addition_value · INT"] -->|必填| N
    N -->|输出| Z["selected_images · IMAGE<br/>num_frames · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start_frame` | `INT` | 0 ～ 10000 |
| 必填 | `end_frame` | `INT` | 1 ～ 10000 |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `addition_value` | `INT` | 0 ～ 10000 |
| 输出 1 | `selected_images` | `IMAGE` | 图像批次 |
| 输出 2 | `num_frames` | `INT` | 整数 |

<a name="node-2"></a>

### Mask Selector

工作流标识 `MaskSelector`　·　菜单 `baicai`

```mermaid
flowchart LR
    N["Mask Selector"]
    A["masks · MASK<br/>start_frame · INT<br/>end_frame · INT<br/>addition_value · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `start_frame` | `INT` | 0 ～ 10000 |
| 必填 | `end_frame` | `INT` | 1 ～ 10000 |
| 必填 | `addition_value` | `INT` | 0 ～ 10000 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-3"></a>

### Int Operations

工作流标识 `IntOperationsNode`　·　菜单 `baicai/Operations`

```mermaid
flowchart LR
    N["Int Operations"]
    A["num1 · INT<br/>num2 · INT<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["result · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num1` | `INT` | 整数 |
| 必填 | `num2` | `INT` | 整数 |
| 必填 | `operation` | `COMBO` | `add` / `subtract` |
| 输出 1 | `result` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-4"></a>

### Mask Frame Skipping

工作流标识 `MaskFrameSkipping`　·　菜单 `baicai/mask`

```mermaid
flowchart LR
    N["Mask Frame Skipping"]
    A["masks · MASK<br/>skip_count · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `skip_count` | `INT` | 0 ～ 100 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-5"></a>

### Mask Generator

工作流标识 `MaskGenerator`　·　菜单 `baicai/mask`

```mermaid
flowchart LR
    N["Mask Generator"]
    A["num_masks · INT<br/>mask_height · INT<br/>mask_width · INT<br/>mask_color · COMBO"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_masks` | `INT` | 整数 |
| 必填 | `mask_height` | `INT` | 1 ～ 4096 |
| 必填 | `mask_width` | `INT` | 1 ～ 4096 |
| 必填 | `mask_color` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-6"></a>

### Frame Skipping

工作流标识 `FrameSkipping`　·　菜单 `baicai/picture`

```mermaid
flowchart LR
    N["Frame Skipping"]
    A["images · IMAGE<br/>skip_initial_frames · INT"] -->|必填| N
    N -->|输出| Z["skipped_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `skip_initial_frames` | `INT` | 整数 |
| 输出 1 | `skipped_images` | `IMAGE` | 图像批次 |

<a name="node-7"></a>

### Frame Truncating

工作流标识 `FrameTruncating`　·　菜单 `baicai/picture`

```mermaid
flowchart LR
    N["Frame Truncating"]
    A["images · IMAGE<br/>keep_frames · INT"] -->|必填| N
    N -->|输出| Z["truncated_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `keep_frames` | `INT` | 整数 |
| 输出 1 | `truncated_images` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)
