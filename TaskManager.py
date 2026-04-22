# Final Exam AIDI 2004 - Mohit Sharma

class TaskManager:
    def addTask(self, title, priority):
        return {"title": title, "priority": priority}

    def deleteTask(self, task_id):
        # Deletes a task using its ID
        return f"Task {task_id} deleted"
