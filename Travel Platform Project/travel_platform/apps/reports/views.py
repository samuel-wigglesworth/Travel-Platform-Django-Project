from django.shortcuts import render
from apps.payments.models import Payment

def revenue_report(request):
    payments = Payment.objects.filter(status='Completed')
    total = sum(p.amount for p in payments)
    return render(request, 'reports/revenue.html', {'total': total})