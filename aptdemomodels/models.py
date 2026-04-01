from django.db import models


# ─────────────────────────────────────────
# 1. ABSTRACT MODEL
# ─────────────────────────────────────────
class BaseModel(models.Model):
    """
    Abstract model - shares common fields
    No table created for this
    """
    name    = models.CharField(max_length=100)
    email   = models.EmailField()
    phone   = models.CharField(max_length=15)

    class Meta:
        abstract = True  # ← No table created

    def __str__(self):
        return self.name


# ─────────────────────────────────────────
# 2. TIMESTAMP MODEL (also abstract)
# ─────────────────────────────────────────
class TimeStampModel(models.Model):
    """
    Timestamp model - shares date fields
    No table created for this
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True  # ← No table created


# ─────────────────────────────────────────
# REAL MODELS — Inheriting Abstract + Timestamp
# ─────────────────────────────────────────
class Customer(BaseModel, TimeStampModel):
    """
    Inherits name, email, phone from BaseModel
    Inherits created_at, updated_at from TimeStampModel
    OWN table created ✅
    """
    loyalty_points = models.IntegerField(default=0)

    class Meta:
        db_table = 'customer'

    def __str__(self):
        return f"Customer - {self.name}"


class Vendor(BaseModel, TimeStampModel):
    """
    Inherits name, email, phone from BaseModel
    Inherits created_at, updated_at from TimeStampModel
    OWN table created ✅
    """
    shop_name = models.CharField(max_length=100)

    class Meta:
        db_table = 'vendor'

    def __str__(self):
        return f"Vendor - {self.shop_name}"


# ─────────────────────────────────────────
# 3. PROXY MODEL
# ─────────────────────────────────────────
class PremiumCustomerManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(loyalty_points__gte=100)


class RegularCustomerManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(loyalty_points__lt=100)


class PremiumCustomer(Customer):
    """
    Proxy of Customer
    Same table as Customer ✅
    Only shows customers with loyalty_points >= 100
    """
    objects = PremiumCustomerManager()

    class Meta:
        proxy = True  # ← Same table as Customer

    def give_reward(self):
        return f"{self.name} gets a reward! 🎁"


class RegularCustomer(Customer):
    """
    Proxy of Customer
    Same table as Customer ✅
    Only shows customers with loyalty_points < 100
    """
    objects = RegularCustomerManager()

    class Meta:
        proxy = True  # ← Same table as Customer

    def send_upgrade_offer(self):
        return f"{self.name} get upgrade offer! 📧"