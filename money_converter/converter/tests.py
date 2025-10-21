from django.test import TestCase
from django.urls import reverse


class ConverterViewsTest(TestCase):
	def test_index_get(self):
		resp = self.client.get(reverse('converter:index'))
		self.assertEqual(resp.status_code, 200)
		self.assertContains(resp, 'Money Converter')

	def test_conversion_happy_path(self):
		resp = self.client.post(reverse('converter:convert'), {
			'amount': '100',
			'from': 'USD',
			'to': 'EUR',
		})
		self.assertEqual(resp.status_code, 200)
		# 100 USD -> EUR (rate 0.92) => 92.0
		self.assertContains(resp, '92.0')

	def test_invalid_amount(self):
		resp = self.client.post(reverse('converter:convert'), {
			'amount': 'abc',
			'from': 'USD',
			'to': 'EUR',
		})
		self.assertEqual(resp.status_code, 200)
		self.assertContains(resp, 'Invalid amount')

	def test_unknown_currency(self):
		resp = self.client.post(reverse('converter:convert'), {
			'amount': '10',
			'from': 'XXX',
			'to': 'USD',
		})
		self.assertEqual(resp.status_code, 200)
		self.assertContains(resp, 'Unknown currency')

	def test_php_conversion(self):
		# 100 USD -> PHP (rate 56.0) => 5600.0
		resp = self.client.post(reverse('converter:convert'), {
			'amount': '100',
			'from': 'USD',
			'to': 'PHP',
		})
		self.assertEqual(resp.status_code, 200)
		self.assertContains(resp, '5600.0')


# Create your tests here.
