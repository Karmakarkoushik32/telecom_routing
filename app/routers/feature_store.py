from fastapi import APIRouter, Depends, Query
from app.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.sql_models import Point, Line, Polygon

router = APIRouter(prefix="/feature_store", tags=["feature_store"])

@router.get("/{project_id}/{layer_id}/get")
async def get_features(project_id: int, layer_id: int,
                       where: str = None,
                       bbox: list[float] = Query(None),
                       limit: int = 100,
                       offset: int = 0,
                       db: AsyncSession = Depends(get_db)):
    
    # For demonstration, we fetch points only. Extend for lines/polygons
    query = select(Point).where(Point.project_f_key == project_id, Point.layer_f_key == layer_id)
    result = await db.execute(query)
    features = result.scalars().all()
    return {"features": [f.attributes for f in features]}



