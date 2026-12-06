import os as _os

if _os.name == "nt":
    # On some Windows setups aiohttp's sendfile (TransmitFile) stalls after the
    # headers, so /view and static files never arrive (media cards stuck at
    # "上传中"). The plain read/write fallback is the same as AIOHTTP_NOSENDFILE=1.
    try:
        import aiohttp.web_fileresponse as _fileresponse

        _fileresponse.NOSENDFILE = True
    except Exception:
        pass

from .nodes import (
    FeiHouEasyH3Resolution,
    FeiHouEasyH3,
    FeiHouEasyH3Loader,
    FeiHouEasyH3RemixLoader,
    FeiHouEasyH3ModelAdapter,
    FeiHouEasyH3LoraStack,
    FeiHouEasyH3Output,
    FeiHouEasyH3DurationCrop,
    FeiHouEasyH3PromptPreview,
)

from .face_refine import FeiHouEasyH3FaceRefine
from .production_pack import FeiHouEasyH3ProductionPackLoader
from .dual_sample import (
    FeiHouEasyH3SampleEnhancer1st,
    FeiHouEasyH3SampleEnhancer2nd,
)
from .split_nodes import FeiHouEasyH3RHContinuousOutput, FeiHouEasyH3RHMedia, FeiHouEasyH3RHMediaBridge, FeiHouEasyH3RHSetup, FeiHouEasyH3RHSetupLite
from .production_continuation import FeiHouEasyH3ContinueOut
from .shot_prompts import FeiHouEasyH3ShotPrompts
from .motion_transfer import FeiHouEasyH3MotionCollect, FeiHouEasyH3MotionPreprocess, FeiHouEasyH3MotionSegment
from .film_join import FeiHouEasyH3FilmJoin

NODE_CLASS_MAPPINGS = {
    "FeiHouEasyH3RHFaceRefine": FeiHouEasyH3FaceRefine,
    "FeiHouEasyH3RHProductionPackLoader": FeiHouEasyH3ProductionPackLoader,
    "FeiHouEasyH3RHResolution": FeiHouEasyH3Resolution,
    "FeiHouEasyH3RHRemixLoader": FeiHouEasyH3RemixLoader,
    # RH has distinct Comfy class IDs so it can coexist with the standard edition.
    "FeiHouEasyH3RHLoraStack": FeiHouEasyH3LoraStack,
    "FeiHouEasyH3RHLoader": FeiHouEasyH3Loader,
    "FeiHouEasyH3RHModelAdapter": FeiHouEasyH3ModelAdapter,
    "FeiHouEasyH3RH": FeiHouEasyH3,
    "FeiHouEasyH3RHOutput": FeiHouEasyH3Output,
    "FeiHouEasyH3RHDurationCrop": FeiHouEasyH3DurationCrop,
    "FeiHouEasyH3RHPromptPreview": FeiHouEasyH3PromptPreview,
    "FeiHouEasyH3RHSampleEnhancer1st": FeiHouEasyH3SampleEnhancer1st,
    "FeiHouEasyH3RHSampleEnhancer2nd": FeiHouEasyH3SampleEnhancer2nd,
    "FeiHouEasyH3RHMedia": FeiHouEasyH3RHMedia,
    "FeiHouEasyH3RHMediaBridge": FeiHouEasyH3RHMediaBridge,
    "FeiHouEasyH3RHSetup": FeiHouEasyH3RHSetup,
    "FeiHouEasyH3RHSetupLite": FeiHouEasyH3RHSetupLite,
    "FeiHouEasyH3RHContinuousOutput": FeiHouEasyH3RHContinuousOutput,
    "FeiHouEasyH3RHContinueOut": FeiHouEasyH3ContinueOut,
    "FeiHouEasyH3RHShotPrompts": FeiHouEasyH3ShotPrompts,
    "FeiHouEasyH3RHMotionPreprocess": FeiHouEasyH3MotionPreprocess,
    "FeiHouEasyH3RHMotionSegment": FeiHouEasyH3MotionSegment,
    "FeiHouEasyH3RHMotionCollect": FeiHouEasyH3MotionCollect,
    "FeiHouEasyH3RHFilmJoin": FeiHouEasyH3FilmJoin,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "FeiHouEasyH3RHFaceRefine": "FeiHou Easy H3 Face Refine (Experimental) · RH",
    "FeiHouEasyH3RHProductionPackLoader": "FeiHou Easy H3 Production Pack Loader · RH",
    "FeiHouEasyH3RHResolution": "FeiHou Easy H3 Resolution · RH",
    "FeiHouEasyH3RHRemixLoader": "FeiHou Easy H3 Remix加载器 · RH",
    "FeiHouEasyH3RHLoraStack": "加载LoRA（仅模型）· RH",
    "FeiHouEasyH3RHLoader": "FeiHou Easy H3 加载器 · RH",
    "FeiHouEasyH3RHModelAdapter": "FeiHou Easy H3 模型中转 · RH",
    "FeiHouEasyH3RH": "ComfyUI-FeiHou-Easy-H3-RH",
    "FeiHouEasyH3RHOutput": "FeiHou Easy H3 输出 · RH",
    "FeiHouEasyH3RHDurationCrop": "FeiHou Easy H3 数字人/MV 时长裁剪 · RH",
    "FeiHouEasyH3RHPromptPreview": "FeiHou Easy H3 提示词预览 · RH",
    "FeiHouEasyH3RHSampleEnhancer1st": "FeiHou Easy H3 1st Sample Enhancer（一采）· RH",
    "FeiHouEasyH3RHSampleEnhancer2nd": "FeiHou Easy H3 2nd Sample Enhancer（二采）· RH",
    "FeiHouEasyH3RHMedia": "FeiHou Easy H3 Media · RH",
    "FeiHouEasyH3RHMediaBridge": "FeiHou Easy H3 Media Bridge（媒体桥接）· RH",
    "FeiHouEasyH3RHSetup": "FeiHou Easy H3 Setup · RH",
    "FeiHouEasyH3RHSetupLite": "FeiHou Easy H3 Setup Lite · RH",
    "FeiHouEasyH3RHContinuousOutput": "FeiHou Easy H3 Continuous 输出 · RH",
    "FeiHouEasyH3RHContinueOut": "FeiHou Easy H3 接续合并 · RH",
    "FeiHouEasyH3RHShotPrompts": "FeiHou Easy H3 分镜提示词 · RH",
    "FeiHouEasyH3RHMotionPreprocess": "H3动作迁移预处理 · RH",
    "FeiHouEasyH3RHMotionSegment": "FeiHou Easy H3 Motion Segment（动作迁移分段）· RH",
    "FeiHouEasyH3RHMotionCollect": "FeiHou Easy H3 Motion Collect（动作迁移收束）· RH",
    "FeiHouEasyH3RHFilmJoin": "FeiHou Easy H3 完整视频拼接 · RH",
}

WEB_DIRECTORY = "./web"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
