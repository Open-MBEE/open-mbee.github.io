import unittest
from components import organization_card, resource_card, panel

class ComponentsTest(unittest.TestCase):
    def test_escape_and_metadata(self):
        card = organization_card('<Name>', 'A & B', 'Description <x>', 'https://example.org/?a=1&b=2', metadata=True)
        self.assertIn('&lt;Name&gt;', card)
        self.assertIn('A &amp; B', card)
        self.assertIn('itemprop="description"', card)
        self.assertIn('a=1&amp;b=2', card)
        self.assertIn('rel="noopener"', card)

    def test_optional_fields(self):
        card = organization_card('Name', 'Partner')
        self.assertNotIn('itemprop', card)
        self.assertNotIn('<a', card.replace('<article', ''))
        self.assertNotIn('<p>', card)

    def test_resource_is_one_escaped_link(self):
        card = resource_card('<Title>', 'A & B', 'partners.html', 'Read')
        self.assertEqual(card.count('<a '), 1)
        self.assertIn('&lt;Title&gt;', card)
        self.assertNotIn('target=', card)

    def test_panel_trusted_content_and_heading(self):
        self.assertIn('<h2>&lt;Title&gt;</h2><p>Content</p>', panel('<Title>', '<p>Content</p>', heading_level=2))
        with self.assertRaises(ValueError):
            panel('Title', '', heading_level=1)

    def test_reject_active_urls(self):
        for url in ('javascript:alert(1)', 'data:text/html,hi', '//example.org'):
            with self.assertRaises(ValueError):
                resource_card('Title', 'Description', url, 'Read')
