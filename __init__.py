from typing_extensions import override
from comfy_api.latest import ComfyExtension, io

from .nodes import (
    ShowoT2I,
    ShowoInpaint,
    ShowoExtrapolate,
    ShowoUnderstanding,
    Showo2T2I,
    Showo2Understanding,
)


class ShowoExtension(ComfyExtension):
    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [
            ShowoT2I,
            ShowoInpaint,
            ShowoExtrapolate,
            ShowoUnderstanding,
            Showo2T2I,
            Showo2Understanding,
        ]


async def comfy_entrypoint() -> ShowoExtension:
    return ShowoExtension()
