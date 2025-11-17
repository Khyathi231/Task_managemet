from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='home'),
    path('add_task/',views.add_task,name='add'),
    path('update_task/<int:id>',views.update_task,name='update'),
    path('delete_task/<int:id>',views.delete_task,name='delete'),
    path('history/',views.history_read,name='history'),
    path('restore/<int:id>',views.restore_task,name='restore'),
    path('delete_history_task/<int:id>',views.delete_task_history,name='history_delete'),
    path('restore_all/',views.restore_all,name='restore_all'),
    path('delete_all/',views.delete_all,name='delete_all')

]
