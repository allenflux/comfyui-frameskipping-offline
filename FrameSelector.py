
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_e33eb1e92b'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import torch

class FrameSelector:
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "start_frame": ("INT", {
                    "default": 0,
                    "min": 0, 
                    "max": 10000, 
                    "step": 1, 
                    "display": "number" 
                }),
                "end_frame": ("INT", {
                    "default": 1,
                    "min": 1, 
                    "max": 10000, 
                    "step": 1, 
                    "display": "number" 
                }),
                "images": ("IMAGE",),  # 输入的一系列图片，类型为"IMAGE"
                "addition_value": ("INT", {
                    "default": 0,
                    "min": 0, 
                    "max": 10000, 
                    "step": 1, 
                    "display": "number" 
                }),
            },
        }

    RETURN_TYPES = ("IMAGE", "INT")
    RETURN_NAMES = ("selected_images", "num_frames")

    FUNCTION = "select_frames"

    CATEGORY = "baicai"

    def select_frames(self, start_frame, end_frame, images, addition_value):
        total_frames = images.shape[0]

        # 将addition_value先加到end_frame
        adjusted_end_frame = end_frame + addition_value

        if start_frame >= total_frames or adjusted_end_frame >= total_frames or start_frame < 0 or adjusted_end_frame < 0:
            selected_images = _om.guarded_empty((0, *images.shape[1:]), dtype=images.dtype)
            num_frames = 0
        else:
            selected_images = images[start_frame:adjusted_end_frame, :, :, :]
            num_frames = selected_images.shape[0]

        return (selected_images, num_frames)

    @classmethod
    def IS_CHANGED(cls, start_frame, end_frame, addition_value):
        return f"{start_frame}-{end_frame}-{addition_value}"

NODE_CLASS_MAPPINGS = {
    "FrameSelector": FrameSelector
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "FrameSelector": "Frame Selector"
}
