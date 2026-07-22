import re
from urllib.parse import urlsplit

from django import template
from django.utils.html import escape, format_html, mark_safe


register = template.Library()
LINK_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
SAFE_SCHEMES = {'http', 'https', 'mailto'}


def _is_safe_url(url: str) -> bool:
    if not url:
        return False

    parsed_url = urlsplit(url)
    if parsed_url.scheme in SAFE_SCHEMES:
        return True

    return url.startswith('/') or url.startswith('#')


@register.filter
def render_news_title(value):
    text = str(value or '')
    parts = []
    last_index = 0

    for match in LINK_PATTERN.finditer(text):
        if match.start() > last_index:
            parts.append(escape(text[last_index:match.start()]))

        label = escape(match.group(1))
        url = match.group(2)
        if _is_safe_url(url):
            parts.append(format_html('<a href="{}" class="text-blue-600 hover:text-blue-700 transition-colors">{}</a>', url, label))
        else:
            parts.append(escape(match.group(0)))
        last_index = match.end()

    if last_index < len(text):
        parts.append(escape(text[last_index:]))

    return mark_safe(''.join(str(part) for part in parts))