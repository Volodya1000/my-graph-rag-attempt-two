from abc import ABC
from dataclasses import dataclass

from src.domain.entities.chunk import Chunk
from src.domain.value_objects.long_description import LongDescription
from src.domain.value_objects.name import Name
from src.domain.value_objects.description import Description

@dataclass
class BaseGraphNode(ABC):
    id:str

@dataclass
class EntityGraphNode(BaseGraphNode):
    name: Name
    description: Description

    #в каких чанках упоминается эта сущность. Из чанка можно выйти на нужные документы
    chunk_ids: list[str]

@dataclass
class GraphNodeWithChunk(BaseGraphNode):
    chunk: Chunk

    prev_chunk: Chunk|None

    next_chunk: Chunk|None


@dataclass
class CommunityNode(BaseGraphNode):
    community_name: Name
    community_description: LongDescription

    participants: list[BaseGraphNode]

@dataclass
class SummaryGraphNode(BaseGraphNode):
    summary_name:Name

    summary_content:LongDescription

    node_sources_of_summary:list[BaseGraphNode]


