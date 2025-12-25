# serializers.py
from rest_framework import serializers
from .models import Talaba, Tolov, Qongiroqtarixi, Sms, Talabagasms, Ochirish, TGQ, TQ, Tqoshish, MT, KV
from .models import KURS_CHOICES, TALABA_HOLATI_CHOICES, MOLIYAVIY_HOLATI_CHOICES,TOLOV_TURI_CHOICES
from .models import Izoh

# serializers.py
from .models import TOLOV_TURI_CHOICES  # ← Import qilish

class TolovSerializer(serializers.ModelSerializer):
    xodim_name = serializers.CharField(source='xodim.get_full_name', read_only=True, allow_null=True)
    yaratilgan_vaqt = serializers.DateTimeField(format="%d.%m.%Y %H:%M", read_only=True)
    turi_display = serializers.CharField(source='get_turi_display', read_only=True)

    class Meta:
        model = Tolov
        fields = "__all__"

    def get_fields(self):
        fields = super().get_fields()
        fields['turi'].choices = dict(TOLOV_TURI_CHOICES)
        return fields

class TalabaSerializer(serializers.ModelSerializer):
    kurs_display = serializers.CharField(source='get_kurs_display', read_only=True)
    talaba_holati_display = serializers.CharField(source='get_talaba_holati_display', read_only=True)
    moliyaviy_holati_display = serializers.CharField(source='get_moliyaviy_holati_display', read_only=True)
    guruh_full = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField(format="%d.%m.%Y %H:%M", read_only=True)
    qoshilgan_sana = serializers.DateField(format="%d.%m.%Y", read_only=True)

    # Nested to‘lovlar
    tolovlar = TolovSerializer(many=True, read_only=True)

    class Meta:
        model = Talaba
        fields = '__all__'

    def get_guruh_full(self, obj):
        return f"{obj.get_kurs_display()} {obj.guruh_nomi or 'First Course'} ({obj.dars_vaqti})"

    # Swaggerda dropdown chiqishi uchun
    def get_fields(self):
        fields = super().get_fields()
        fields['kurs'].choices = dict(KURS_CHOICES)
        fields['talaba_holati'].choices = dict(TALABA_HOLATI_CHOICES)
        fields['moliyaviy_holati'].choices = dict(MOLIYAVIY_HOLATI_CHOICES)
        return fields


class IzohSerializer(serializers.ModelSerializer):
    xodim_name = serializers.CharField(source='xodim.get_full_name', read_only=True, allow_null=True)
    yaratilgan_vaqt = serializers.DateTimeField(format="%d.%m.%Y %H:%M", read_only=True)

    class Meta:
        model = Izoh
        fields = "__all__"

    def get_xodim_name(self, obj):
        return obj.xodim.get_full_name() if obj.xodim else "Anonim"


class QongiroqtarixiSerializer(serializers.ModelSerializer):

    class Meta:
        model = Qongiroqtarixi
        fields = "__all__"

class SmsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sms
        fields = "__all__"


from rest_framework import serializers
from .models import ActivityLog


class ActivityLogSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = ActivityLog
        fields = [
            'id',
            'title',
            'description',
            'action_type',
            'user',
            'user_name',
            'related_id',
            'related_name',
            'created_at'
        ]
        read_only_fields = ['created_at']
from rest_framework import serializers
from .models import LidTarixi


class LidTarixiSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = LidTarixi
        fields = [
            'id',
            'lid_id',
            'action',
            'title',
            'description',
            'user',
            'user_name',
            'created_at'
        ]
        read_only_fields = ['created_at', 'user']
class TalabagasmsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Talabagasms
        fields = "__all__"

class OchirishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ochirish
        fields = "__all__"


from rest_framework import serializers
from .models import Talaba, Guruh, Tolov, Eslatma


class GuruhSerializer(serializers.ModelSerializer):
    """Guruh serializer"""
    talabalar_soni = serializers.SerializerMethodField()

    class Meta:
        model = Guruh
        fields = ['id', 'nomi', 'kurs_narxi', 'boshlanish_sanasi', 'tugash_sanasi', 'talabalar_soni']

    def get_talabalar_soni(self, obj):
        return obj.talabalar.count()


class TolovlarSerializer(serializers.ModelSerializer):
    """To'lov serializer"""
    talaba_nomi = serializers.CharField(source='talaba.ism', read_only=True)
    guruh_nomi = serializers.CharField(source='guruh.nomi', read_only=True)

    class Meta:
        model = Tolov
        fields = [
            'id', 'talaba', 'talaba_nomi', 'guruh', 'guruh_nomi',
            'miqdor', 'turi', 'tolov_usuli', 'sana', 'izoh',
            'xodim', 'yaratilgan_vaqt'
        ]


class EslatmaSerializer(serializers.ModelSerializer):
    """Eslatma serializer"""
    talaba_nomi = serializers.CharField(source='talaba.ism', read_only=True)

    class Meta:
        model = Eslatma
        fields = [
            'id', 'talaba', 'talaba_nomi', 'sarlavha', 'izoh',
            'teglar', 'tafsilotlar', 'sana', 'xodim', 'yaratilgan_vaqt'
        ]


class TalabalarSerializer(serializers.ModelSerializer):
    """Talaba serializer"""
    guruh_nomi = serializers.CharField(source='guruh.nomi', read_only=True)
    tolovlar = TolovlarSerializer(many=True, read_only=True)
    eslatmalar = EslatmaSerializer(many=True, read_only=True)

    class Meta:
        model = Talaba
        fields = [
            'id', 'ism', 'familiya', 'telefon', 'balans',
            'guruh', 'guruh_nomi', 'qo\'shilgan_sana', 'holat',
            'to\'lovlar', 'eslatmalar'
        ]


class TalabaQisqaSerializer(serializers.ModelSerializer):
    """Talaba qisqa ma'lumot serializer (to'lovlar va eslatmalarsiz)"""
    guruh_nomi = serializers.CharField(source='guruh.nomi', read_only=True)

    class Meta:
        model = Talaba
        fields = [
            'id', 'ism', 'familiya', 'telefon', 'balans',
            'guruh', 'guruh_nomi', 'qo\'shilgan_sana', 'holat'
        ]


class TGQSerializer(serializers.ModelSerializer):
        class Meta:
            model = TGQ
            fields = "__all__"
class TQSerializer(serializers.ModelSerializer):
    class Meta:
        model = TQ
        fields = "__all__"

class TqoshishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tqoshish
        fields = "__all__"

class MTSerializer(serializers.ModelSerializer):
    class Meta:
        model = MT
        fields = "__all__"


class KVSerializer(serializers.ModelSerializer):
    class Meta:
        model = KV
        fields = "__all__"
