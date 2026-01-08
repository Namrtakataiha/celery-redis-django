import os
from celery import Celery
from time import sleep
from datetime import timedelta
from celery.schedules import crontab 
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myclerypro.settings')

app = Celery('myclerypro')


app.config_from_object('django.conf:settings', namespace='CELERY')


app.autodiscover_tasks()
app.conf.worker_pool = 'solo'

@app.task(name='addition_task')
def add(x,y):
    # sleep(3)
    return x+y

app.conf.beat_schedule={
    'every-10-SEC':{
        'task':'myapp.tasks.clear_session_cache',
        'schedule':crontab(minute='*/1'),
        'args':('11111',)}
}


# @app.task(bind=True, ignore_result=True)
# def debug_task(self):
#     print(f'Request: {self.request!r}')