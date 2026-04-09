from django.shortcuts import render
from .models import Order

# Create your views here.
def landing(request):
    return render(request, 'landing.html')


import razorpay
def paynow(request):
    if request.method=='POST':
        amount1 = request.POST.get('amount')
        print(amount1)
        amount=float(amount1)*100
        client = razorpay.Client(auth =("rzp_test_pr99iascS1WRtU" , "UTDIzPGwICnAssu3Q3lk7zUi"))
        data={'amount':amount,'currency':'INR'}
        payment=client.order.create(data=data)
        print(payment)
        Order.objects.create(
            order_id=payment.get('id'),
            amount=int(amount1)
            
        )
        return render(request,'landing.html',{'payment':payment,'amount':amount1})
    
def pay_status(request):
    print(request.POST)
    rpi=request.POST.get('razorpay_payment_id')
    rpi=request.POST.get('razorpay_order_id')
    old_rpi=Order.objects.get(order_id=rpi)
    old_rpi.razorpay_id=rpi
    old_rpi.status=True
    old_rpi.save()
    return render(request,'success.html')

        



