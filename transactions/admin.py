from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'transaction_date', 'description', 'amount', 'transaction_type']
    list_filter = ['transaction_type', 'transaction_date', 'user']
    search_fields = ['description', 'user__username']
    ordering = ['-transaction_date']
