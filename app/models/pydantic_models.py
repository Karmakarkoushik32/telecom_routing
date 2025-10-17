from pydantic import BaseModel
from typing import Optional, List, Dict

class ProjectCreate(BaseModel):
    name: str

class ProjectOut(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

class LayerCreate(BaseModel):
    name: str

class LayerOut(BaseModel):
    id: int
    name: str
    project_f_key: int
    class Config:
        orm_mode = True

class FeatureQuery(BaseModel):
    where: Optional[str] = None
    bbox: Optional[List[float]] = None
    limit: Optional[int] = 100
    offset: Optional[int] = 0
