from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..models import sql_models as models
from ..models import pydantic_models as schemas
from ..database import get_db

router = APIRouter(prefix="/projects", tags=["projects"])

@router.post("/get_or_create", response_model=schemas.ProjectOut)
async def get_or_create_project(project: schemas.ProjectCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Project).where(models.Project.name == project.name))
    db_project = result.scalar_one_or_none()
    if not db_project:
        db_project = models.Project(name=project.name)
        db.add(db_project)
        await db.commit()
        await db.refresh(db_project)
    return db_project
