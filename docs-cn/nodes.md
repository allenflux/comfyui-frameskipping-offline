# FrameSkipping · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<details>
<summary>跳转到菜单分组</summary>

- [baicai](#group-1) (2)
- [baicai/Operations](#group-2) (1)
- [baicai/mask](#group-3) (2)
- [baicai/picture](#group-4) (2)

</details>

<a name="group-1"></a>

### baicai

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Frame Selector](ports-01.md#node-1) | `FrameSelector` | 4 / 0 | `IMAGE` · `INT` |
| [Mask Selector](ports-01.md#node-2) | `MaskSelector` | 4 / 0 | `MASK` |

<a name="group-2"></a>

### baicai/Operations

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Int Operations](ports-01.md#node-3) | `IntOperationsNode` | 3 / 0 | `INT` |

<a name="group-3"></a>

### baicai/mask

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Mask Frame Skipping](ports-01.md#node-4) | `MaskFrameSkipping` | 2 / 0 | `MASK` |
| [Mask Generator](ports-01.md#node-5) | `MaskGenerator` | 4 / 0 | `MASK` |

<a name="group-4"></a>

### baicai/picture

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Frame Skipping](ports-01.md#node-6) | `FrameSkipping` | 2 / 0 | `IMAGE` |
| [Frame Truncating](ports-01.md#node-7) | `FrameTruncating` | 2 / 0 | `IMAGE` |
