from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [

    # ─────────────────────────────
    # 🔐 Authentication
    # ─────────────────────────────
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ─────────────────────────────
    # 💰 Transactions
    # ─────────────────────────────
    path('transactions/', views.TransactionListCreateView.as_view(), name='transaction-list-create'),
    path('transactions/<int:pk>/', views.TransactionDetailView.as_view(), name='transaction-detail'),

    # ─────────────────────────────
    # 👤 Users
    # ─────────────────────────────
    path('users/', views.UserListView.as_view(), name='user-list'),
    path('users/<int:user_id>/transactions/', views.UserTransactionsView.as_view(), name='user-transactions'),

    # ─────────────────────────────
    # 📊 Reports
    # ─────────────────────────────
    path('reports/', views.ReportsView.as_view(), name='reports'),
]