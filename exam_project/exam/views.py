from django.shortcuts import render
# Import the processing function and catalog from your script
from .P1 import process_order, CATALOG


def order_view(request):
    receipt_data = None
    if request.method == 'POST':
        isbns = request.POST.getlist('isbn')
        quantities = request.POST.getlist('quantity')

        order_items = []
        for i in range(len(isbns)):
            if isbns[i] and quantities[i]:
                try:
                    order_items.append({
                        'isbn': isbns[i],
                        'quantity': int(quantities[i])
                    })
                except (ValueError, IndexError):
                    continue

        # Process the order to get the receipt string
        if order_items:
            receipt_data = process_order(order_items)

    # Pass the catalog and receipt to the template
    context = {
        'catalog': CATALOG,
        'receipt': receipt_data,
    }
    # Always render the same template, passing the receipt if it exists
    return render(request, 'bookstore_app/order_form.html', context)