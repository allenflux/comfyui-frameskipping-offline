# FrameSkipping · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FrameSelector` · Menu `baicai`

![Frame Selector · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start_frame` | `INT` | 0 to 10000 |
| Required | `end_frame` | `INT` | 1 to 10000 |
| Required | `images` | `IMAGE` | Image batch |
| Required | `addition_value` | `INT` | 0 to 10000 |
| Output 1 | `selected_images` | `IMAGE` | Image batch |
| Output 2 | `num_frames` | `INT` | Integer |

<a name="node-2"></a>

### Mask Selector

Workflow ID `MaskSelector` · Menu `baicai`

![Mask Selector · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `start_frame` | `INT` | 0 to 10000 |
| Required | `end_frame` | `INT` | 1 to 10000 |
| Required | `addition_value` | `INT` | 0 to 10000 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-3"></a>

### Int Operations

Workflow ID `IntOperationsNode` · Menu `baicai/Operations`

![Int Operations · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num1` | `INT` | Integer |
| Required | `num2` | `INT` | Integer |
| Required | `operation` | `COMBO` | `add` / `subtract` |
| Output 1 | `result` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-4"></a>

### Mask Frame Skipping

Workflow ID `MaskFrameSkipping` · Menu `baicai/mask`

![Mask Frame Skipping · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `skip_count` | `INT` | 0 to 100 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-5"></a>

### Mask Generator

Workflow ID `MaskGenerator` · Menu `baicai/mask`

![Mask Generator · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_masks` | `INT` | Integer |
| Required | `mask_height` | `INT` | 1 to 4096 |
| Required | `mask_width` | `INT` | 1 to 4096 |
| Required | `mask_color` | `COMBO` | Dropdown |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-6"></a>

### Frame Skipping

Workflow ID `FrameSkipping` · Menu `baicai/picture`

![Frame Skipping · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `skip_initial_frames` | `INT` | Integer |
| Output 1 | `skipped_images` | `IMAGE` | Image batch |

<a name="node-7"></a>

### Frame Truncating

Workflow ID `FrameTruncating` · Menu `baicai/picture`

![Frame Truncating · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `keep_frames` | `INT` | Integer |
| Output 1 | `truncated_images` | `IMAGE` | Image batch |

[Node index](nodes.md)
