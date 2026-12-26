from typing import Any, Callable, Dict, Iterable, List, NamedTuple, NewType, Optional, Sized, Tuple, Type, TypeVar, Union, Literal
import torch
from torch import Tensor
from omegaconf import OmegaConf, DictConfig

def broadcast(tensor, src=0):
    if torch.distributed.is_available() and torch.distributed.is_initialized():
        torch.distributed.broadcast(tensor, src=src)
    return tensor

def parse_structured(fields: Any, cfg: Optional[Union[dict, DictConfig]] = None) -> Any:
    return OmegaConf.structured(fields(**cfg))
