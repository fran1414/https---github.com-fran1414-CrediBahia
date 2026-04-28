from django.urls import path
from . import views

urlpatterns = [
    # URLs de Empreendedor
    path('', views.list, name='empreendedor_list'),
    path('adicionar/', views.add, name='empreendedor_add'),
    path('<int:pk>/editar/', views.update, name='empreendedor_update'),
    path('<int:pk>/deletar/', views.delete, name='empreendedor_delete'),
    path('<int:pk>/detalhes/', views.detalhar, name='empreendedor_detalhar'),
    
    # URLs de Documento
    path('documentos/', views.documento_list, name='documento_list'),
    path('<int:empreendedor_pk>/documento/adicionar/', views.documento_add, name='documento_add'),
    path('documento/<int:pk>/editar/', views.documento_update, name='documento_update'),
    path('documento/<int:pk>/deletar/', views.documento_delete, name='documento_delete'),
    path('documento/<int:pk>/detalhes/', views.documento_detalhar, name='documento_detalhar'),
    
    # URLs de Histórico Crédito
    path('historico/', views.historico_list, name='historico_list'),
    path('<int:empreendedor_pk>/historico/adicionar/', views.historico_add, name='historico_add'),
    path('historico/<int:pk>/editar/', views.historico_update, name='historico_update'),
    path('historico/<int:pk>/deletar/', views.historico_delete, name='historico_delete'),
    path('historico/<int:pk>/detalhes/', views.historico_detalhar, name='historico_detalhar'),
]
