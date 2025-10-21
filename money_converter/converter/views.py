from django.shortcuts import render
from django.http import HttpResponseBadRequest

# Simple offline exchange rates relative to USD for demo/testing.
# In a real app you'd call an API and cache results.
RATES = {
	'USD': 1.0,
	'EUR': 0.92,
	'GBP': 0.78,
	'JPY': 150.0,
	'CAD': 1.35,
	# Additional currencies
	'PHP': 56.0,   # Philippine Peso (example static rate: 1 USD = 56 PHP)
	'AUD': 1.48,   # Australian Dollar
	'CHF': 0.91,   # Swiss Franc
	'CNY': 7.2,    # Chinese Yuan
	'INR': 83.0,   # Indian Rupee
}



def index(request):
	"""Render the converter form."""
	context = {'rates': sorted(RATES.keys())}
	return render(request, 'converter/index.html', context)


def convert(request):
	"""Handle conversion POST and show result."""
	if request.method != 'POST':
		return HttpResponseBadRequest('POST required')

	from_currency = request.POST.get('from')
	to_currency = request.POST.get('to')
	amount = request.POST.get('amount')

	try:
		amount = float(amount)
	except (TypeError, ValueError):
		context = {'error': 'Invalid amount', 'rates': sorted(RATES.keys())}
		return render(request, 'converter/index.html', context)

	if from_currency not in RATES or to_currency not in RATES:
		context = {'error': 'Unknown currency', 'rates': sorted(RATES.keys())}
		return render(request, 'converter/index.html', context)

	# Convert: amount_in_usd = amount / rate_from; result = amount_in_usd * rate_to
	amount_in_usd = amount / RATES[from_currency]
	result = amount_in_usd * RATES[to_currency]

	context = {
		'rates': sorted(RATES.keys()),
		'from_currency': from_currency,
		'to_currency': to_currency,
		'amount': amount,
		'result': round(result, 4),
	}
	return render(request, 'converter/index.html', context)
