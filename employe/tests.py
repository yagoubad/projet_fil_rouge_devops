from django.test import TestCase


class HomeRedirectTests(TestCase):
    def test_home_redirects_to_admin(self):
        response = self.client.get('/', HTTP_HOST='127.0.0.1')

        self.assertRedirects(response, '/admin/', fetch_redirect_response=False)
