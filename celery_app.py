from celery import Celery

celery_app = Celery(
    "tarefas_tarefas",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/1",
    include=["tasks"],
)

celery_app.conf.update(
    task_track_started=True,
    result_expires=3600,
    result_persistent=True,
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_default_queue="tarefas",
)
