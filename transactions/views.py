from django.contrib.auth.models import User
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth, TruncYear
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from .models import Transaction
from .serializers import TransactionSerializer, UserSerializer, RegisterSerializer
from .filters import TransactionFilter


# ─── Auth ────────────────────────────────────────────────────────────────────

class RegisterView(generics.CreateAPIView):
    """POST /api/auth/register/ — Create new user (public)"""
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# ─── Transactions ─────────────────────────────────────────────────────────────

class TransactionListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/transactions/ — List all transactions (paginated, filterable)
    POST /api/transactions/ — Create a new transaction
    """
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]
    filterset_class = TransactionFilter
    ordering_fields = ['transaction_date', 'amount', 'created_at']

    def get_queryset(self):
        # Admin sees all; regular users see only their own
        if self.request.user.is_staff:
            return Transaction.objects.all().select_related('user')
        return Transaction.objects.filter(user=self.request.user).select_related('user')


class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/transactions/<id>/ — Retrieve a transaction
    PUT    /api/transactions/<id>/ — Full update
    PATCH  /api/transactions/<id>/ — Partial update
    DELETE /api/transactions/<id>/ — Delete
    """
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Transaction.objects.all().select_related('user')
        return Transaction.objects.filter(user=self.request.user).select_related('user')


# ─── Users ────────────────────────────────────────────────────────────────────

class UserListView(generics.ListAPIView):
    """GET /api/users/ — List all users (admin only)"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]


class UserTransactionsView(generics.ListAPIView):
    """GET /api/users/<user_id>/transactions/ — Get transactions for a specific user"""
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]
    filterset_class = TransactionFilter

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        # Users can only see their own; admin can see anyone's
        if self.request.user.is_staff or self.request.user.id == user_id:
            return Transaction.objects.filter(user_id=user_id).select_related('user')
        return Transaction.objects.none()


# ─── Reports ──────────────────────────────────────────────────────────────────

class ReportsView(APIView):
    """
    GET /api/reports/?period=monthly&year=2024
    GET /api/reports/?period=yearly
    GET /api/reports/?period=summary
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        period = request.query_params.get('period', 'summary')
        year = request.query_params.get('year')

        # Scope: admin sees all, user sees own
        if request.user.is_staff:
            qs = Transaction.objects.all()
        else:
            qs = Transaction.objects.filter(user=request.user)

        # Optional year filter
        if year:
            qs = qs.filter(transaction_date__year=year)

        if period == 'monthly':
            data = (
                qs
                .annotate(month=TruncMonth('transaction_date'))
                .values('month', 'transaction_type')
                .annotate(total=Sum('amount'), count=Count('id'))
                .order_by('month', 'transaction_type')
            )
            report = self._format_monthly(data)

        elif period == 'yearly':
            data = (
                qs
                .annotate(year=TruncYear('transaction_date'))
                .values('year', 'transaction_type')
                .annotate(total=Sum('amount'), count=Count('id'))
                .order_by('year', 'transaction_type')
            )
            report = self._format_yearly(data)

        else:  # summary
            income = qs.filter(transaction_type='income').aggregate(
                total=Sum('amount'), count=Count('id')
            )
            expense = qs.filter(transaction_type='expense').aggregate(
                total=Sum('amount'), count=Count('id')
            )
            total_income = income['total'] or 0
            total_expense = expense['total'] or 0
            report = {
                'period': 'summary',
                'total_income': total_income,
                'total_expense': total_expense,
                'net_balance': total_income - total_expense,
                'income_transactions': income['count'],
                'expense_transactions': expense['count'],
                'total_transactions': (income['count'] or 0) + (expense['count'] or 0),
            }

        return Response({'report': report, 'period': period, 'user': request.user.username})

    def _format_monthly(self, data):
        months = {}
        for row in data:
            key = row['month'].strftime('%Y-%m')
            if key not in months:
                months[key] = {'month': key, 'income': 0, 'expense': 0, 'net': 0, 'transactions': 0}
            months[key][row['transaction_type']] += float(row['total'] or 0)
            months[key]['transactions'] += row['count']
        for m in months.values():
            m['net'] = m['income'] - m['expense']
        return list(months.values())

    def _format_yearly(self, data):
        years = {}
        for row in data:
            key = row['year'].strftime('%Y')
            if key not in years:
                years[key] = {'year': key, 'income': 0, 'expense': 0, 'net': 0, 'transactions': 0}
            years[key][row['transaction_type']] += float(row['total'] or 0)
            years[key]['transactions'] += row['count']
        for y in years.values():
            y['net'] = y['income'] - y['expense']
        return list(years.values())
