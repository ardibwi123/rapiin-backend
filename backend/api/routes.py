from fastapi import APIRouter
from backend.models.schemas import ConvertRequest
from backend.services.document_service import DocumentService
from backend.workers.task_queue import TaskQueue

router = APIRouter()
service = DocumentService()
queue = TaskQueue()

@router.post("/convert/html")
async def convert_html(req: ConvertRequest):
    return service.convert_to_html(req.content)

@router.post("/convert/docx")
async def convert_docx(req: ConvertRequest):
    task_id = queue.add_task(service.convert_to_docx, req.content)
    return {"task_id": task_id}

@router.get("/task/{task_id}")
async def get_task(task_id: str):
    return queue.get_result(task_id)