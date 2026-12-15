# FrameSkipping · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [baicai](#group-1) (2)
- [baicai/Operations](#group-2) (1)
- [baicai/mask](#group-3) (2)
- [baicai/picture](#group-4) (2)

</details>

<a name="group-1"></a>

### baicai

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Frame Selector](ports-01.md#node-1) | `FrameSelector` | 4 / 0 | `IMAGE` · `INT` |
| [Mask Selector](ports-01.md#node-2) | `MaskSelector` | 4 / 0 | `MASK` |

<a name="group-2"></a>

### baicai/Operations

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Int Operations](ports-01.md#node-3) | `IntOperationsNode` | 3 / 0 | `INT` |

<a name="group-3"></a>

### baicai/mask

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Frame Skipping](ports-01.md#node-4) | `MaskFrameSkipping` | 2 / 0 | `MASK` |
| [Mask Generator](ports-01.md#node-5) | `MaskGenerator` | 4 / 0 | `MASK` |

<a name="group-4"></a>

### baicai/picture

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Frame Skipping](ports-01.md#node-6) | `FrameSkipping` | 2 / 0 | `IMAGE` |
| [Frame Truncating](ports-01.md#node-7) | `FrameTruncating` | 2 / 0 | `IMAGE` |
