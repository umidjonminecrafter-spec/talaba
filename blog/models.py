# models.py
from django.db import models
from django.contrib.auth.models import User

KURS_CHOICES = [
    ('frontend', 'FrontEnd'),
    ('backend', 'BackEnd'),
    ('fullstack', 'FullStack'),
    ('mobile', 'Mobile'),
]

TALABA_HOLATI_CHOICES = [
    ('faol', 'Faol'),
    ('pauza', 'Pauza'),
    ('tugagan', 'Tugagan'),
]

MOLIYAVIY_HOLATI_CHOICES = [
    ('tolangan', 'To‘langan'),
    ('qarzdor', 'Qarzdor'),
    ('ortiqcha', 'Ortiqcha to‘langan'),
]

class Talaba(models.Model):
    foto = models.ImageField("Foto", upload_to='talabalar/', blank=True, null=True)
    ism = models.CharField("Ism", max_length=255)
    telefon = models.CharField("Telefon", max_length=20, unique=True)
    id_kodi = models.CharField("ID kodi", max_length=20, blank=True, null=True)

    # Kurs va guruh
    kurs = models.CharField("Kurs", max_length=50, choices=KURS_CHOICES)
    dars_vaqti = models.CharField("Dars vaqti", max_length=50)  # 09:00
    guruh_nomi = models.CharField("Guruh nomi", max_length=100, blank=True)  # First Course

    oqituvchi = models.CharField("O‘qituvchi", max_length=255)
    mashgulotlar_boshlanishi = models.DateField("Boshlanish sanasi")
    mashgulotlar_tugashi = models.DateField("Tugash sanasi")

    balans = models.DecimalField("Balans", max_digits=12, decimal_places=0, default=0)
    oy_balansi = models.DecimalField("Oylik balans", max_digits=12, decimal_places=0, default=0)
    bu_talaba_uchun_narx = models.DecimalField("Bu talaba uchun narx", max_digits=12, decimal_places=0, default=500000)

    guruh_boyicha = models.CharField("Guruh bo‘yicha", max_length=50, blank=True)  # # / #

    # Holatlar
    talaba_holati = models.CharField("Talaba holati", max_length=20, choices=TALABA_HOLATI_CHOICES, default='faol')
    moliyaviy_holati = models.CharField("Moliyaviy holati", max_length=20, choices=MOLIYAVIY_HOLATI_CHOICES, default='tolangan')

    # Sana maydonlari
    qoshilgan_sana = models.DateField("Qo‘shilgan sana", auto_now_add=True)
    faollashtirilgan_sana = models.DateField("Faollashtirilgan sana", null=True, blank=True)

    # Qo‘shimcha
    teg = models.CharField("Teglar", max_length=255, blank=True, null=True)
    qoshilma_id = models.CharField("Qo‘shilma ID", max_length=50, blank=True, null=True)
    izoh = models.TextField("Izoh", blank=True, null=True)

    created_at = models.DateTimeField("Yaratilgan vaqt", auto_now_add=True)

    def __str__(self):
        return f"{self.ism} - {self.telefon}"

    class Meta:
        verbose_name = "Talaba"
        verbose_name_plural = "Talabalar"
        ordering = ['-created_at']


TOLOV_TURI_CHOICES = [
    ('naqd', 'Naqd'),
    ('plastik', 'Plastik'),
    ('tuzum', 'Tuzum'),
]

class Tolov(models.Model):
    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE, related_name='tolovlar')
    sana = models.DateField("Sana")
    turi = models.CharField("Turi", max_length=20, choices=TOLOV_TURI_CHOICES)
    miqdor = models.DecimalField("Miqdor", max_digits=12, decimal_places=0)
    izoh = models.TextField("Izoh", blank=True)
    xodim = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Xodim"
    )
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.talaba.ism} - {self.get_turi_display()} {self.miqdor} UZS"



class Izoh(models.Model):
    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE, related_name='izohlar')
    matn = models.TextField("Izoh matni")
    xodim = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Xodim")
    yaratilgan_vaqt = models.DateTimeField("Yaratilgan vaqt", auto_now_add=True)

    def __str__(self):
        return f"{self.talaba.ism} - {self.yaratilgan_vaqt.strftime('%d.%m.%Y %H:%M')}"

    class Meta:
        ordering = ['-yaratilgan_vaqt']
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"
class Qongiroqtarixi(models.Model):
    sana = models.DateField("Sana", auto_now_add=True)
    natija = models.CharField("Natija", max_length=20)
    davomiyligi = models.CharField("Davimiyligi", max_length=20)
    telefon = models.CharField("Telefon", max_length=20)
    vaqti = models.DateField("Vaqti", auto_now_add=True)
    audio = models.FileField("Audio", upload_to="audio", null=True, blank=True)
    def __str__(self):
        return f"{self.sana} - {self.natija}"
class Sms(models.Model):
    sms = models.CharField("Sms", max_length=1000)
    xodim = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Xodim")
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return  f"{self.sms}"


from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class ActivityLog(models.Model):
    ACTION_TYPES = [
        ('create', 'Yaratildi'),
        ('update', 'Yangilandi'),
        ('delete', 'O‘chirildi'),
        ('payment', 'To‘lov'),
        ('status', 'Holat o‘zgardi'),
        ('group', 'Guruh'),
    ]

    title = models.CharField(max_length=255)  # Masalan: "Yangi talaba qo‘shildi"
    description = models.TextField(blank=True)
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES)

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='activities'
    )

    related_id = models.PositiveIntegerField(null=True, blank=True)
    related_name = models.CharField(max_length=100, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class LidTarixi(models.Model):
    ACTIONS = [
        ('created', 'Lid yaratildi'),
        ('updated', 'Lid yangilandi'),
        ('deleted', 'Lid o‘chirildi'),
        ('status', 'Holati o‘zgardi'),
        ('comment', 'Izoh qo‘shildi'),
    ]

    lid_id = models.PositiveIntegerField()  # qaysi lid ekanligi
    action = models.CharField(max_length=20, choices=ACTIONS)

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='lid_tarixlari'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Lid {self.lid_id} – {self.title}"



class Talabagasms(models.Model):
    sms = models.CharField("Sms", max_length=1000)


class Ochirish(models.Model):
    STATUS_CHOICES = [
        ('joriy_guruh','guruh'),
        ('barcha_guruhlar','guruh'),]
    is_active = models.BooleanField(default=True)
    guruh = models.CharField(max_length=255,choices=STATUS_CHOICES)


from django.db import models
from django.core.validators import RegexValidator


class Guruh(models.Model):
    """Guruhlar modeli"""
    nomi = models.CharField(max_length=200)
    kurs_narxi = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    boshlanish_sanasi = models.DateField()
    tugash_sanasi = models.DateField()

    class Meta:
        db_table = 'guruhlar'
        verbose_name = 'Guruh'
        verbose_name_plural = 'Guruhlar'

    def __str__(self):
        return self.nomi


class Talabalar(models.Model):
    """Talabalar modeli"""
    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)
    telefon_regex = RegexValidator(
        regex=r'^\d{9,12}$',
        message="Telefon raqam 9-12 raqamdan iborat bo'lishi kerak"
    )
    telefon = models.CharField(validators=[telefon_regex], max_length=12)
    balans = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    guruh = models.ForeignKey(Guruh, on_delete=models.SET_NULL, null=True, related_name='talabalar')
    qoshilgan_sana = models.DateField(auto_now_add=True)
    holat = models.CharField(
        max_length=20,
        choices=[
            ('Faol', 'Faol'),
            ('Nofaol', 'Nofaol'),
        ],
        default='Faol'
    )

    class Meta:
        db_table = 'talabalar'
        verbose_name = 'Talaba'
        verbose_name_plural = 'Talabalar'

    def __str__(self):
        return f"{self.ism} {self.familiya}"


class Tolovlar(models.Model):
    """To'lovlar modeli"""
    TOLOV_TURLARI = [
        ('to\'lov', 'To\'lov'),
        ('qaytarish', 'Qaytarish'),
    ]

    TOLOV_USULLARI = [
        ('Naqd pul', 'Naqd pul'),
        ('Plastik kartasi', 'Plastik kartasi'),
        ('Bank hisobi', 'Bank hisobi'),
        ('Click', 'Click'),
        ('Payme', 'Payme'),
        ('Uzum', 'Uzum'),
        ('Humo', 'Humo'),
    ]

    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE, related_name='tolovlar_soni')
    guruh = models.ForeignKey(Guruh, on_delete=models.SET_NULL, null=True, blank=True)
    miqdor = models.DecimalField(max_digits=10, decimal_places=2)
    turi = models.CharField(max_length=20, choices=TOLOV_TURLARI)
    tolov_usuli = models.CharField(max_length=50, choices=TOLOV_USULLARI)
    sana = models.DateField()
    izoh = models.TextField(blank=True, null=True)
    xodim = models.CharField(max_length=200)  # To'lovni qabul qilgan xodim
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tolovlar'
        verbose_name = 'To\'lov'
        verbose_name_plural = 'To\'lovlar'
        ordering = ['-sana', '-yaratilgan_vaqt']

    def __str__(self):
        return f"{self.talaba} - {self.miqdor} UZS"


class Eslatma(models.Model):
    """Eslatmalar modeli"""
    talaba = models.ForeignKey(Talaba, on_delete=models.CASCADE, related_name='eslatmalar')
    sarlavha = models.CharField(max_length=200)
    izoh = models.TextField(max_length=255, blank=True)
    teglar = models.CharField(max_length=200, blank=True)
    tafsilotlar = models.CharField(max_length=200, blank=True)  # Talaba yoki guruh
    sana = models.DateTimeField()
    xodim = models.CharField(max_length=200, blank=True)
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'eslatmalar'
        verbose_name = 'Eslatma'
        verbose_name_plural = 'Eslatmalar'
        ordering = ['-sana']

    def __str__(self):
        return self.sarlavha

class TGQ(models.Model):
    STATUS_CHOICES = [
        ('Backend', 'backend'),
        ('Frontend', 'frontend'),
    ]

    guruhni_tanlang = models.CharField(
        "guruh",
        max_length=120,
        choices=STATUS_CHOICES
    )
class TQ(models.Model):
    TOLOV_USULI_CHOICES = [
        ('naqd', 'Naqd pul'),
        ('plastik', 'Plastik kartasi'),
        ('bank', 'Bank hisobi'),
        ('payme', 'Payme'),
        ('click', 'Click'),
        ('uzum', 'Uzum'),
        ('humo', 'Humo'),
    ]

    tolov_usuli = models.CharField(
        max_length=20,
        choices=TOLOV_USULI_CHOICES,
        default='naqd')
    sum = models.CharField("sum", max_length=100)
    guruhni_tanlang = models.ForeignKey(TGQ, on_delete=models.CASCADE, related_name='tq_guruh')

    def __str__(self):
         return self.sum

class Tqoshish(models.Model):
    talaba = models.CharField("talaba", max_length=100)
    balans = models.CharField("balans", max_length=100)
    guruh = models.ForeignKey(TGQ, on_delete=models.CASCADE, related_name='tgq_guruh')
    tolov_usuli = models.ForeignKey(TQ, on_delete=models.CASCADE, related_name='tq_tolov')
    miqdor = models.DecimalField(max_digits=10, decimal_places=2)
    sana = models.DateField(auto_now_add=True)
    izoh = models.TextField(blank=True, null=True)
    def __str__(self):
        return f"{self.talaba} - {self.miqdor} UZS"


class MT(models.Model):
    talaba = models.CharField("talaba", max_length=100)
    guruh = models.ForeignKey(TGQ, on_delete=models.CASCADE, related_name='mt_guruhlar')
    miqdor = models.DecimalField(max_digits=10, decimal_places=2)
    sana = models.DateField(auto_now_add=True)
    izoh = models.TextField(blank=True, null=True)
    def __str__(self):
        return f"{self.talaba} - {self.miqdor} UZS"

class KV(models.Model):
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)
    ism = models.CharField("ism", max_length=100)
    tekshirish_raqami = models.CharField("tekshirish raqami", max_length=100)
    kompaniya = models.CharField("kompaniya", max_length=100)
    talaba = models.CharField("talaba", max_length=100)
    telefon = models.CharField("telefon", max_length=100)
    balans = models.CharField("balans", max_length=100)
    guruhlar = models.ForeignKey(TGQ, on_delete=models.CASCADE, related_name='kv_guruhlar')
    kurs_narxi = models.CharField("kurs narxi", max_length=100)
    oqituvchi = models.CharField("oqituvchi", max_length=100)
    tolov_miqdori = models.DecimalField(max_digits=10, decimal_places=2)
    xodim = models.CharField("xodim", max_length=100)
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.talaba} - {self.kompaniya} UZS"




