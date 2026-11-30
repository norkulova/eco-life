from django.urls import path
from . import views as v
urlpatterns = [path('modul/<int:num>/', v.module_view, name='module'), path('', v.home, name='home'), path('royxat/', v.register, name='register'), path('tasdiqlash/', v.verify, name='verify'),
    path('tasdiqlash/holat/', v.verify_status, name='verify_status'), path('kirish/', v.login_view, name='login'), path('chiqish/', v.logout_view, name='logout'),
    path('panel/', v.dashboard, name='dashboard'), path('monitoring/', v.monitoring, name='monitoring'), path('challenge/', v.challenge_done, name='challenge_done')]
