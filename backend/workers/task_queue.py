import threading
import uuid

class TaskQueue:

    def __init__(self):
        self.tasks = {}

    def add_task(self, func, content):
        task_id = str(uuid.uuid4())
        self.tasks[task_id] = {"status": "processing", "result": None}

        def run():
            result = func(content)
            self.tasks[task_id] = {
                "status": "done",
                "result": result
            }

        threading.Thread(target=run).start()
        return task_id

    def get_result(self, task_id):
        return self.tasks.get(task_id, {"status": "not_found"})