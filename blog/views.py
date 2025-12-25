# views.py
from rest_framework import generics, filters, viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Talaba, Tolov, Izoh, Qongiroqtarixi, Sms, Talabagasms, Ochirish, TGQ, TQ, Tqoshish, MT, KV
from .serializers import TalabaSerializer, TolovSerializer, IzohSerializer, QongiroqtarixiSerializer, SmsSerializer, \
    TalabagasmsSerializer, OchirishSerializer, TGQSerializer, TQSerializer, TqoshishSerializer,KVSerializer,MTSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]



class TalabaListCreateView(generics.ListCreateAPIView):
    queryset = Talaba.objects.all()
    serializer_class = TalabaSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = {
        'kurs': ['exact'],
        'talaba_holati': ['exact'],
        'moliyaviy_holati': ['exact'],
        'mashgulotlar_boshlanishi': ['exact', 'gte', 'lte'],
        'mashgulotlar_tugashi': ['exact', 'gte', 'lte'],
        'teg': ['icontains'],
        'qoshilma_id': ['exact'],
    }
    search_fields = ['ism', 'telefon', 'oqituvchi', 'izoh']
    ordering_fields = ['created_at', 'balans', 'mashgulotlar_boshlanishi']
    ordering = ['-created_at']


class TalabaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Talaba.objects.all()
    serializer_class = TalabaSerializer


class TolovListCreateView(generics.ListCreateAPIView):
    serializer_class = TolovSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        talaba_id = self.kwargs['pk']
        return Tolov.objects.filter(talaba_id=talaba_id).order_by('-sana')
    def perform_create(self, serializer):
        talaba_id = self.kwargs['pk']
        talaba = Talaba.objects.get(id=talaba_id)
        xodim = self.request.user if self.request.user.is_authenticated else None
        tolov = serializer.save(talaba=talaba, xodim=xodim)
        talaba.balans += tolov.miqdor
        talaba.save()



class IzohListCreateView(generics.ListCreateAPIView):
    serializer_class = IzohSerializer

    def get_queryset(self):
        talaba_id = self.kwargs['pk']
        return Izoh.objects.filter(talaba_id=talaba_id)

    def perform_create(self, serializer):
        talaba_id = self.kwargs['pk']
        talaba = Talaba.objects.get(id=talaba_id)
        xodim = self.request.user if self.request.user.is_authenticated else None
        serializer.save(talaba=talaba, xodim=xodim)

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        response.data = {
            "success": True,
            "message": "Izoh qo‘shildi!",
            "izoh": response.data
        }
        return response



class IzohListView(generics.ListAPIView):
    serializer_class = IzohSerializer

    def get_queryset(self):
        talaba_id = self.kwargs['pk']
        return Izoh.objects.filter(talaba_id=talaba_id).order_by('-yaratilgan_vaqt')
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        if not queryset.exists():
            return Response({
                "message": "Bo‘sh",
                "izohlar": []
            })

        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "message": "Izohlar mavjud",
            "izohlar": serializer.data
        })


class QongiroqtarixiViewset(viewsets.ModelViewSet):
    queryset = Qongiroqtarixi.objects.all()
    serializer_class = QongiroqtarixiSerializer


class SmsViewSet(viewsets.ModelViewSet):
    queryset = Sms.objects.all()
    serializer_class = SmsSerializer







from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import ActivityLog
from .serializers import ActivityLogSerializer


class ActivityLogListCreateView(generics.ListCreateAPIView):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['action_type', 'user']
    search_fields = ['title', 'description', 'related_name']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import LidTarixi
from .serializers import LidTarixiSerializer


class LidTarixiListCreateView(generics.ListCreateAPIView):
    serializer_class = LidTarixiSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['action']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        lid_id = self.kwargs['lid_id']
        return LidTarixi.objects.filter(lid_id=lid_id)

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user,
            lid_id=self.kwargs['lid_id']
        )


class TalabagasmsViewSet(viewsets.ModelViewSet):
    queryset = Talabagasms.objects.all()
    serializer_class = TalabagasmsSerializer


class OchirishRetrieveDestroyAPIView(generics.RetrieveDestroyAPIView):
    queryset = Ochirish.objects.all()
    serializer_class = OchirishSerializer


from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Sum
from .models import Talabalar, Guruh, Tolovlar, Eslatma
from .serializers import (
    TalabalarSerializer, TalabaQisqaSerializer,
    GuruhSerializer, TolovlarSerializer, EslatmaSerializer
)


class GuruhViewSet(viewsets.ModelViewSet):
    """
    Guruhlar uchun CRUD operatsiyalari
    """
    queryset = Guruh.objects.all()
    serializer_class = GuruhSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nomi']
    ordering_fields = ['boshlanish_sanasi', 'nomi']
    ordering = ['-boshlanish_sanasi']


class TalabalarViewSet(viewsets.ModelViewSet):
    """
    Talabalar uchun CRUD operatsiyalari va filterlash
    """
    queryset = Talabalar.objects.select_related('guruh').prefetch_related('to\'lovlar', 'eslatmalar')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['guruh', 'holat']
    search_fields = ['ism', 'familiya', 'telefon']
    ordering_fields = ['ism', 'qo\'shilgan_sana', 'balans']
    ordering = ['-qo\'shilgan_sana']

    def get_serializer_class(self):
        """List uchun qisqa, boshqalar uchun to'liq serializer"""
        if self.action == 'list':
            return TalabaQisqaSerializer
        return TalabalarSerializer

    @action(detail=False, methods=['get'])
    def qarzdarlar(self, request):
        """Qarzdor talabalarni filterlash"""
        qarzdarlar = self.queryset.filter(balans__lt=0)
        serializer = self.get_serializer(qarzdarlar, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def faol_talabalar(self, request):
        """Faol talabalarni filterlash"""
        faol = self.queryset.filter(holat='Faol')
        serializer = self.get_serializer(faol, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def balans_tarixi(self, request, pk=None):
        """Talabaning to'lov tarixini ko'rish"""
        talaba = self.get_object()
        tolovlar = talaba.tolovlar.all()
        serializer = TolovSerializer(tolovlar, many=True)
        return Response(serializer.data)


class TolovlarViewSet(viewsets.ModelViewSet):
    """
    To'lovlar uchun CRUD operatsiyalari va filterlash
    """
    queryset = Tolov.objects.select_related('talaba', 'guruh')
    serializer_class = TolovSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['talaba', 'guruh', 'turi', 'tolov_usuli', 'sana']
    search_fields = ['talaba__ism', 'talaba__familiya', 'xodim']
    ordering_fields = ['sana', 'miqdor', 'yaratilgan_vaqt']
    ordering = ['-sana', '-yaratilgan_vaqt']

    def create(self, request, *args, **kwargs):
        """To'lov qo'shganda talaba balansini yangilash"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        tolov = serializer.save()
        talaba = tolov.talaba

        # Balansni yangilash
        if tolov.turi == 'to\'lov':
            talaba.balans += tolov.miqdor
        else:  # qaytarish
            talaba.balans -= tolov.miqdor
        talaba.save()

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def destroy(self, request, *args, **kwargs):
        """To'lovni o'chirganda balansni qaytarish"""
        tolov = self.get_object()
        talaba = tolov.talaba

        # Balansni qaytarish
        if tolov.turi == 'to\'lov':
            talaba.balans -= tolov.miqdor
        else:  # qaytarish
            talaba.balans += tolov.miqdor
        talaba.save()

        return super().destroy(request, *args, **kwargs)

    @action(detail=False, methods=['get'])
    def kunlik_tolovlar(self, request):
        """Kunlik to'lovlar statistikasi"""
        from datetime import date
        bugun = date.today()
        tolovlar = self.queryset.filter(sana=bugun, turi='to\'lov')
        jami = tolovlar.aggregate(Sum('miqdor'))['miqdor__sum'] or 0

        return Response({
            'sana': bugun,
            'tolovlar_soni': tolovlar.count(),
            'jami_summa': jami
        })

    @action(detail=False, methods=['get'])
    def tolov_usullari_stat(self, request):
        """To'lov usullari bo'yicha statistika"""
        from django.db.models import Count

        statistika = self.queryset.filter(turi='to\'lov').values('tolov_usuli').annotate(
            soni=Count('id'),
            jami=Sum('miqdor')
        ).order_by('-jami')

        return Response(statistika)


class EslatmaViewSet(viewsets.ModelViewSet):
    """
    Eslatmalar uchun CRUD operatsiyalari
    """
    queryset = Eslatma.objects.select_related('talaba')
    serializer_class = EslatmaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['talaba', 'sana']
    search_fields = ['sarlavha', 'izoh', 'teglar']
    ordering_fields = ['sana', 'yaratilgan_vaqt']
    ordering = ['-sana']

    @action(detail=False, methods=['get'])
    def bugungi_eslatmalar(self, request):
        """Bugungi eslatmalar"""
        from datetime import date
        bugun = date.today()
        eslatmalar = self.queryset.filter(sana__date=bugun)
        serializer = self.get_serializer(eslatmalar, many=True)
        return Response(serializer.data)
class TGQViewSet(viewsets.ModelViewSet):
    queryset = TGQ.objects.all()
    serializer_class = TGQSerializer


class TQViewSet(viewsets.ModelViewSet):
    queryset = TQ.objects.all()
    serializer_class = TQSerializer

class TqoshishViewSet(viewsets.ModelViewSet):
    queryset = Tqoshish.objects.all()
    serializer_class = TqoshishSerializer

class MTViewSet(viewsets.ModelViewSet):
    queryset = MT.objects.all()
    serializer_class = MTSerializer

class KVViewSet(viewsets.ModelViewSet):
    queryset = KV.objects.all()
    serializer_class = KVSerializer