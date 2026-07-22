from django.test import SimpleTestCase

from .templatetags.news_extras import render_news_title


class RenderNewsTitleTests(SimpleTestCase):
	def test_renders_safe_links_in_blue(self):
		html = str(render_news_title('MIoTLab [award](https://example.com) announced'))

		self.assertIn('<a href="https://example.com" class="text-blue-600 hover:text-blue-700 transition-colors">award</a>', html)

	def test_escapes_html_outside_links(self):
		html = str(render_news_title('<img src=x onerror=alert(1)> [safe](https://example.com)'))

		self.assertIn('&lt;img src=x onerror=alert(1)&gt;', html)
		self.assertIn('<a href="https://example.com" class="text-blue-600 hover:text-blue-700 transition-colors">safe</a>', html)

	def test_rejects_javascript_urls(self):
		html = str(render_news_title('Click [me](javascript:alert(1)) now'))

		self.assertNotIn('<a href="javascript:alert(1)"', html)
		self.assertIn('[me](javascript:alert(1))', html)
