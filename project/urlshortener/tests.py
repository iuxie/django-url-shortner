from django.test import TestCase
from django.urls import reverse

from .services import generate_short_code
from .models import Url

def create_url(url: str):
    short_code = generate_short_code()
    return Url.objects.create(original_url=url, short_code=short_code)

class UrlRedirectViewTests(TestCase):
    def test_non_existent_code(self):
        response = self.client.get(reverse('urlshortener:redirect', args=('qualquer',)))
        self.assertEqual(response.status_code, 404)

    def test_existing_code(self):
        url = create_url('https://youtube.com/')
        view_access = reverse('urlshortener:redirect', args=(url.short_code,))
        response = self.client.get(view_access)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, url.original_url, fetch_redirect_response=False)

    def test_one_access_increment_count_to_1(self):
        url = create_url('https://youtube.com/')
        view_access = reverse('urlshortener:redirect', args=(url.short_code,))
        self.client.get(view_access)
        url.refresh_from_db()
        self.assertEqual(url.access_count, 1)

    def test_two_accesses_increment_count_to_2(self):
        url = create_url('https://youtube.com/')
        view_access = reverse('urlshortener:redirect', args=(url.short_code,))
        self.client.get(view_access)
        self.client.get(view_access)
        url.refresh_from_db()
        self.assertEqual(url.access_count, 2)

    def test_acess_not_preclude_other(self):
        url1 = create_url('https://youtube.com/')
        url2 = create_url('https://linkedin.com/')
        url1_access = reverse('urlshortener:redirect', args=(url1.short_code,))
        response = self.client.get(url1_access)
        url1.refresh_from_db()
        url2.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(url1.access_count, 1)
        self.assertEqual(url2.access_count, 0)
        self.assertRedirects(response, url1.original_url, fetch_redirect_response=False)
