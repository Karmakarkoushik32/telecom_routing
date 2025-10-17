from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from ..jobs.push_to_postgres import push_to_postgres_task
from ..models import sql_models as models
from ..database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
import os

router = APIRouter(prefix="/upload_layer", tags=["layers"])
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/{project_id}")
async def upload_layer(
    project_id: int, file: UploadFile = File(...), db: AsyncSession = Depends(get_db)
):
    # Generate unique task/file id
    task_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{task_id}_{file.filename}")
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # Save uploaded file
    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {e}")

    # Create a new layer for the project
    new_layer = models.Layer(
        name=file.filename,
        project_f_key=project_id,
        geometry_type="point",  # You can detect type dynamically later
    )

    try:
        db.add(new_layer)
        await db.flush()  # ensure new_layer.id is generated
        await db.commit()
        await db.refresh(new_layer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create layer: {e}")

    # Here you can trigger your background ingestion task if needed
    # e.g. background_tasks.add_task(push_to_postgres_task, project_id, new_layer.id, file_path)

    return {"status": "success", "data": new_layer.id, "task_id": task_id}
