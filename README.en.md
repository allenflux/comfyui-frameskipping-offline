# FrameSkipping

[简体中文](README.md) · English

## About

Select, skip or trim matching ranges in image and mask sequences to keep edits aligned across frames.

**Features**

- Select frame ranges from image and mask sequences
- Skip a chosen number of leading frames
- Return the selected frame count as a separate output

<a name="catalog"></a>

[Browse all 7 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Trim frames and masks in sync</summary>

1. Load frames and masks.
2. Set the start and end frames.
3. Select the same range in both.
4. Check alignment frame by frame.

Nodes · [Frame Selector](docs-en/ports-01.md#node-1) · [Mask Selector](docs-en/ports-01.md#node-2)

![Trim frames and masks in sync (Chinese diagram)](docs-cn/art/workflow.svg)

![Frame Selector wiring diagram](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Frame range selection</summary>

The workflow selects indices in `[1, 3)` from a batch of `4` frames and previews the count.

Example node · [Frame Selector](docs-en/ports-01.md#node-1)

![Frame range selection](docs-cn/art/node-001.svg)

</details>

## ComfyUI workflow

[Frame range selection · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/035-select-frames.json)

The preview should contain `2`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-frameskipping-offline@1.0.7 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Frame Selector`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
