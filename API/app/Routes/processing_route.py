from fastapi import APIRouter, BackgroundTasks, UploadFile, File
from app.Services.bulk_service import bulk_import_service, get_job_status_service

processing_router = APIRouter(prefix='/api')

@processing_router.post('/admin/bulk-import')
async def bulk_import(files: UploadFile = File(...), background_tasks: BackgroundTasks = BackgroundTasks()):
    return bulk_import_service(file=files, background_task=background_tasks)

@processing_router.get('/job/{job_id}')
async def get_job_status(job_id: str):
    return get_job_status_service(job_id)

