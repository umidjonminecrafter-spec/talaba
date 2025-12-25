
from .views import TalabaListCreateView, TalabaDetailView, TolovListCreateView, IzohListCreateView, IzohListView, \
    QongiroqtarixiViewset, SmsViewSet, ActivityLogListCreateView, LidTarixiListCreateView, TalabagasmsViewSet, \
    OchirishRetrieveDestroyAPIView,TGQViewSet,TQViewSet,TqoshishViewSet,KVViewSet,MTViewSet
from django.urls import path
from django.urls import path
from .views import (
    GuruhViewSet, TalabalarViewSet, TolovlarViewSet, EslatmaViewSet,
)


urlpatterns = [
    path('list_create/', TalabaListCreateView.as_view(), name='talaba-list'),
    path('<int:pk>/', TalabaDetailView.as_view(), name='talaba-detail'),
    path('<int:pk>/tolovlar/', TolovListCreateView.as_view(), name='talaba-tolovlar'),
    path('<int:pk>/izohlar/', IzohListCreateView.as_view(), name='talaba-izohlar'),
    path('<int:pk>/izohlar-list/', IzohListView.as_view(), name='talaba-izohlar-jadval'),
    path('qongiroq/',QongiroqtarixiViewset.as_view({'get':'list', 'post':'create', 'put':'update', 'delete':'destroy'}),),
    path('sms/',SmsViewSet.as_view({'get':'list', 'post':'create', 'put':'update', 'delete':'destroy'}),),

    path('tarix/', ActivityLogListCreateView.as_view(), name='activity-list'),


    path('lids/<int:lid_id>/history/', LidTarixiListCreateView.as_view()),
    path('talabaga_sms/',TalabagasmsViewSet.as_view({'get':'list', 'post':'create', 'put':'update', 'delete':'destroy'}),),
    path('<int:pk>/ochirish/',OchirishRetrieveDestroyAPIView.as_view()),


    path('guruhlar/', GuruhViewSet.as_view({'get': 'list', 'post': 'create'}), name='guruh-list'),
    path('guruhlar/<int:pk>/',
         GuruhViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='guruh-detail'),

    # Talabalar - asosiy
    # path('talabalar/', TalabalarViewSet.as_view({'get': 'list', 'post': 'create'}), name='talaba-list'),
    # path('talabalar/<int:pk>/',
    #      TalabalarViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
    #      name='talaba-detail'),
    # Talabalar - maxsus actionlar
    path('talabalar/qarzdarlar/', TalabalarViewSet.as_view({'get': 'qarzdarlar'}), name='talaba-qarzdarlar'),
    path('talabalar/faol/', TalabalarViewSet.as_view({'get': 'faol_talabalar'}), name='talaba-faol'),
    path('talabalar/<int:pk>/balans-tarixi/', TalabalarViewSet.as_view({'get': 'balans_tarixi'}), name='talaba-balans'),
    path('talabalar/<int:pk>/tolovlar/', TolovlarViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='talaba-tolovlar'),
    path('talabalar/<int:pk>/eslatmalar/', EslatmaViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='talaba-eslatmalar'),
    path('talabalar/<int:pk>/eslatmalar-list/', EslatmaViewSet.as_view({'get': 'list'}),
         name='talaba-eslatmalar-jadval'),
    path('talabalar/<int:pk>/ochirish/', TalabalarViewSet.as_view({'get': 'retrieve', 'delete': 'destroy'}),
         name='talaba-ochirish'),

    # To'lovlar
    path('tolovlar/', TolovlarViewSet.as_view({'get': 'list', 'post': 'create'}), name='tolov-list'),
    path('tolovlar/<int:pk>/',
         TolovlarViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='tolov-detail'),
    path('tolovlar/kunlik/', TolovlarViewSet.as_view({'get': 'kunlik_tolovlar'}), name='tolov-kunlik'),
    path('tolovlar/statistika/', TolovlarViewSet.as_view({'get': 'tolov_usullari_stat'}), name='tolov-statistika'),

    # Eslatmalar
    path('eslatmalar/', EslatmaViewSet.as_view({'get': 'list', 'post': 'create'}), name='eslatma-list'),
    path('eslatmalar/<int:pk>/',
         EslatmaViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='eslatma-detail'),
    path('eslatmalar/bugun/', EslatmaViewSet.as_view({'get': 'bugungi_eslatmalar'}), name='eslatma-bugun'),
    path('talabani_guruhga_qoshish/',TGQViewSet.as_view({'get': 'list', 'post': 'create'}),),
    path('tolovni_qaytarish/',TQViewSet.as_view({'get': 'list', 'post': 'create'}),),
    path('tolov_qoshish/',TqoshishViewSet.as_view({'get': 'list', 'post': 'create'}),),
    path('miqdorni_tahrirlash/',MTViewSet.as_view({'get': 'list', 'post': 'create'}),),
    path('miqdorni_tahrirlash/<int:pk>/',MTViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}),),
    path('kvitansiya/',KVViewSet.as_view({'get': 'list', 'post': 'create'}),)




]











