"""Small HTML helpers. Text is escaped; *_html arguments are trusted source HTML."""
from html import escape
from urllib.parse import urlsplit


def _heading(level):
    if level not in (2, 3, 4):
        raise ValueError('heading_level must be 2, 3 or 4')
    return f'h{level}'


def _url(value):
    if urlsplit(value).scheme.lower() not in ('', 'https', 'http', 'mailto') or value.startswith('//'):
        raise ValueError('Use a relative, http(s), or mailto URL')
    return escape(value, quote=True)


def organization_card(name, relationship, description='', website=None, *,
                      link_text=None, heading_level=3, metadata=False, body_html=''):
    """Render an organization. body_html is trusted, repository-authored extra content."""
    tag = _heading(heading_level)
    scope = ' itemscope itemtype="https://schema.org/Organization"' if metadata else ''
    name_prop = ' itemprop="name"' if metadata else ''
    desc_prop = ' itemprop="description"' if metadata else ''
    url_prop = ' itemprop="url"' if metadata else ''
    description_html = f'<p{desc_prop}>{escape(description)}</p>' if description else ''
    link = ''
    if website:
        external = ' target="_blank" rel="noopener"' if urlsplit(website).scheme in ('https', 'http') else ''
        link = f'<p class="links"><a{url_prop} href="{_url(website)}"{external}>{escape(link_text or "Visit " + name)} &rarr;</a></p>'
    return (f'<article class="partner"{scope}><span class="tag">{escape(relationship)}</span>'
            f'<{tag}{name_prop}>{escape(name)}</{tag}>{description_html}{body_html}{link}</article>')


def resource_card(title, description, href, action):
    """One destination per card; all content is plain text."""
    external = ' target="_blank" rel="noopener"' if urlsplit(href).scheme in ('http', 'https') else ''
    return (f'<a class="res" href="{_url(href)}"{external}><h3>{escape(title)}</h3>'
            f'<p>{escape(description)}</p><span class="res-go">{escape(action)} &rarr;</span></a>')


def panel(title, content_html, *, heading_level=3, featured=False):
    """content_html is trusted, repository-authored markup, never user input."""
    tag = _heading(heading_level)
    return f'<section class="panel{" feature" if featured else ""}"><{tag}>{escape(title)}</{tag}>{content_html}</section>'
