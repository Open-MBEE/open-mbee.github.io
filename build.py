#!/usr/bin/env python3
"""Generate the static OpenMBEE site (GitHub Pages ready).

Edit NAV / PAGES below, then run:  python3 build.py
The menu is defined once and injected into every page, so nothing drifts.
"""
from pathlib import Path
from html import escape
from components import organization_card, resource_card, panel

ROOT = Path(__file__).parent
WIKI = "https://github.com/Open-MBEE/open-mbee.github.io/wiki/"

# (label, href, children). children items: (label, href, external) or None for a divider.
NAV = [
    ("Home", "index.html", None),
    ("About", None, [
        ("About Us", "about.html", False),
        ("Impacts", "impacts.html", False),
        ("Publications", WIKI + "Publications", True),
        ("Sponsors", "sponsors.html", False),
    ]),
    ("NumFOCUS Project", "numfocus.html", None),
    ("Contribute", WIKI + "Contribute", None),
    ("Participate", "participate.html", None),
    ("Projects", None, [
        ("opensysml.org", "https://opensysml.org", True),
        ("oosem.opensysml.org", "https://oosem.opensysml.org", True),
        ("flexo-mms.openmbee.org", "https://flexo-mms.openmbee.org", True),
        ("runtime.opensysml.org", "https://runtime.opensysml.org", True),
    ]),
    ("Partners", "partners.html", None),
    ("Community", None, [
        ("Slack", "https://openmbee.slack.com", True),
        ("YouTube", "https://www.youtube.com/channel/UCC4Ucy6P86ozz3pT01H7fmA", True),
        ("LinkedIn", "https://www.linkedin.com/company/openmbee/", True),
        ("Google Group", "https://groups.google.com/forum/#!forum/openmbee", True),
        ("Instagram", "https://www.instagram.com/openmbee", True),
        ("Facebook", "https://facebook.com/openmbee/", True),
        ("Twitter", "https://twitter.com/openmbee", True),
        None,
        ("Code of Conduct", "code-of-conduct.html", False),
        ("Governance", "governance.html", False),
        ("Leadership", "leadership.html", False),
        ("Awards", "awards.html", False),
        ("Fellows", "fellows.html", False),
        ("Licenses", "licenses.html", False),
        ("Brand Guidelines", "brand.html", False),
        ("OpenSysML Brand", "opensysml-brand.html", False),
        ("Workshop Brand", "workshop-brand.html", False),
        None,
        ("INCOSE", "https://www.omgwiki.org/MBSE/doku.php?id=mbse:ecosystems", True),
        ("NumFOCUS", "https://numfocus.org/", True),
    ]),
    ("Events", None, [
        ("workshops.openmbee.org", "https://workshops.openmbee.org", True),
    ]),
    ("Merch", "https://www.teepublic.com/user/phantomeris", None),
]

FAVICON = "brand/favicon.svg"

LOGO = '<img class="logo-img" src="brand/openmbee-logo-horizontal.svg" alt="OpenMBEE" width="154" height="38">'


def link(label, href, external=False):
    ext = ' target="_blank" rel="noopener"' if external or href.startswith(('https://', 'http://', '//')) else ""
    return f'<a href="{escape(href, quote=True)}"{ext}>{escape(label)}</a>'


def nav_html():
    items = []
    for label, href, children in NAV:
        if children is None:
            items.append(f'<li>{link(label, href)}</li>')
            continue
        sub = []
        for c in children:
            if c is None:
                sub.append('<li class="sep" role="separator"></li>')
            else:
                sub.append(f"<li>{link(c[0], c[1], c[2])}</li>")
        items.append(
            f'<li class="has-sub"><button type="button" aria-expanded="false" aria-haspopup="true">{escape(label)}'
            f'<svg viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>'
            f'<ul class="sub">{"".join(sub)}</ul></li>'
        )
    return "\n".join(items)


FONT_LINKS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
              '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
              '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=ABeeZee&display=swap">\n')


SYSML_LOGO_SM = '<img class="sysml-logo" src="img/sysmlv2-logo.png" alt="" width="36" height="35">'


def page(title, body, description, cls="", head_extra=""):
    full_title = "OpenMBEE — Open foundations for digital engineering" if title == "Home" else f"{title} · OpenMBEE"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<link rel="icon" href="{FAVICON}">
<link rel="license" href="licenses.html">
{FONT_LINKS}<link rel="stylesheet" href="css/style.css">
{head_extra}</head>
<body class="{cls}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="OpenMBEE home">{LOGO}</a>
    <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
    <nav id="site-nav" aria-label="Main"><ul>
{nav_html()}
    </ul></nav>
  </div>
</header>
<aside class="banner" aria-label="Announcement">
  <div class="wrap banner-in">
    <span class="banner-tag">Registration and call for participation open</span>
    <p><strong>OpenMBEE Workshop 2027</strong> at <strong>INCOSE IW 2027</strong> and at <strong>Caltech</strong> (February 3&ndash;5, 2027).</p>
    <a class="banner-link" href="https://workshops.openmbee.org" target="_blank" rel="noopener">Details &rarr;</a>
  </div>
</aside>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap foot">
    <div>
      <a class="brand" href="index.html">{LOGO}</a>
      <p class="muted">Connected engineering information for a connected world.</p>
    </div>
    <div>
      <h4>Contact</h4>
      <p>openmbee (at) openmbee.org</p>
      <p class="muted small">The NumFOCUS logo is a trademark of <a href="https://numfocus.org/" target="_blank" rel="noopener">NumFOCUS</a>.</p>
      <p class="muted small sysml-note">{SYSML_LOGO_SM}<span>SysML&reg; and the SysML v2 logo are trademarks of the <a href="https://www.omg.org/" target="_blank" rel="noopener">Object Management Group</a> (OMG).</span></p>
    </div>
    <div>
      <h4>Build on OpenMBEE</h4>
      <p><a href="https://github.com/Open-MBEE" target="_blank" rel="noopener">GitHub organization</a><br>
      <a href="https://flexo-mms-deployment-guide.readthedocs.io/en/latest/index.html" target="_blank" rel="noopener">Flexo MMS docs</a><br>
      <a href="https://mms-reference-implementation.readthedocs.io/en/latest/index.html" target="_blank" rel="noopener">Execubots MMS docs</a><br>
      <a href="https://runtime.opensysml.org" target="_blank" rel="noopener">OpenSysML docs</a></p>
    </div>
  </div>
  <div class="wrap license-bar">
    <span class="lic-label">Dual licensed</span>
    <a class="lic-pill" href="https://www.apache.org/licenses/LICENSE-2.0" target="_blank" rel="noopener license">Apache License 2.0</a>
    <span class="lic-and" aria-hidden="true">+</span>
    <a class="lic-pill" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener license">Creative Commons CC BY 4.0</a>
    <span class="lic-text">Apache 2.0 for code, CC BY 4.0 for media and content. <a href="licenses.html">License details</a></span>
  </div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
"""


def inner(title, html, description, badge="", wide=False):
    body = f'<section class="page-head"><div class="wrap{" head-flex" if badge else ""}"><h1>{escape(title)}</h1>{badge}</div></section>\n<div class="wrap prose{" wide" if wide else ""}">\n{html}\n</div>'
    return page(title, body, description)


# ---------------------------------------------------------------- home
import sys
sys.path.insert(0, str(ROOT))
from home import make_home
from brand import make_brand
from opensysml_brand import make_opensysml_brand
from workshop_brand import make_workshop_brand
HOME = make_home(WIKI)

# ---------------------------------------------------------------- inner pages
def code(text):
    return '<pre class="snippet"><code>' + escape(text.strip("\n")) + '</code></pre>'


LIC_FILES = """my-repo/
  LICENSE              <- Apache License 2.0 text (code)
  LICENSE-CC-BY-4.0    <- CC BY 4.0 text (media and documentation)
  README.md            <- states which license covers what
  src/                 <- code: Apache-2.0
  docs/  images/       <- media: CC-BY-4.0"""

LIC_README = """## License

Code in this repository is licensed under the Apache License 2.0 (see LICENSE).
Documentation, images, models and other media are licensed under the
Creative Commons Attribution 4.0 International license, CC BY 4.0
(see LICENSE-CC-BY-4.0).

SPDX-License-Identifier: Apache-2.0 AND CC-BY-4.0"""

LIC_APACHE = """Copyright <year> <copyright owner>

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License."""

LIC_SPDX = """// SPDX-License-Identifier: Apache-2.0            (code, short form)
<!-- SPDX-License-Identifier: CC-BY-4.0 -->          (documentation and media)"""

LIC_MEDIA = """"<title>" by <author>, <source URL>, is licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/).

Short form:  (c) <year> OpenMBEE contributors, CC BY 4.0"""

LIC_META = '"license": "Apache-2.0 AND CC-BY-4.0"'

LICENSES_HTML = (
    '<p class="lead-dark">OpenMBEE prefers a <strong>dual license</strong>: the <strong>Apache License 2.0</strong> for code and the '
    '<strong>Creative Commons Attribution 4.0 (CC BY 4.0)</strong> license for media and content.</p>'
    '<div class="dual">'
    '<div class="dual-card"><span class="tag">For code</span><h2>Apache License 2.0</h2>'
    '<p>A permissive open source license with an explicit patent grant. Our preferred license for software: source code, scripts, plugins, build files and configuration.</p>'
    '<p><a href="https://www.apache.org/licenses/LICENSE-2.0" target="_blank" rel="noopener license">Read the Apache 2.0 license &rarr;</a></p></div>'
    '<div class="dual-plus" aria-hidden="true">+</div>'
    '<div class="dual-card"><span class="tag">For media and content</span><h2>Creative Commons Attribution 4.0</h2>'
    '<p>Free to share and adapt, including commercially, as long as you give appropriate credit and indicate changes. Our preferred license for documentation, models, images, diagrams, video and other media.</p>'
    '<p><a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener license">Read the CC BY 4.0 license &rarr;</a></p></div>'
    '</div>'
    '<h2>Using other licenses</h2>'
    '<p>Repositories are <strong>not required</strong> to use this standard, but every OpenMBEE repository <strong>does need to use an open source license</strong>. '
    'If a repository uses a different open source license, say so clearly in its <code>LICENSE</code> file and README.</p>'
    '<h2>Recommended marking</h2>'
    '<p>Repositories that follow the OpenMBEE standard should mark the dual license in these ways.</p>'
    '<h3>1. License files</h3>'
    '<p>Put the full text of each license in the repository root.</p>' + code(LIC_FILES) +
    '<h3>2. README</h3>'
    '<p>Add a License section that says which license covers what.</p>' + code(LIC_README) +
    '<h3>3. Source files</h3>'
    '<p>Put the standard Apache 2.0 notice at the top of each source file, or at least an SPDX identifier.</p>' + code(LIC_APACHE) + code(LIC_SPDX) +
    '<h3>4. Media and documentation</h3>'
    '<p>Credit the work where it is reused or published, ideally with title, author, source and license.</p>' + code(LIC_MEDIA) +
    '<h3>5. Package metadata</h3>'
    '<p>Use an SPDX expression in package files such as <code>package.json</code>, <code>pom.xml</code> or <code>pyproject.toml</code>. '
    'Use <code>AND</code> because different parts of the repository fall under different licenses.</p>' + code(LIC_META) +
    '<h2>Attribution</h2>'
    '<p>Please credit OpenMBEE and link to <a href="https://www.openmbee.org" target="_blank" rel="noopener">openmbee.org</a> or the project repository when you reuse our work.</p>'
    '<h2>Trademarks and third-party marks</h2>'
    '<p>These licenses do not cover the OpenMBEE name and logo (see the <a href="brand.html">brand guidelines</a>), nor third-party marks such as the SysML&reg; name and SysML v2 logo (Object Management Group) or the NumFOCUS logo.</p>'
)


PAGES = {
    "about.html": inner("About Us", """
<p>OpenMBEE is an open community built around an open source Model-Based Engineering Environment. The concept is to create an integrated environment for engineering that is driven around connected models. Such environments inherently serve multiple modeling languages as well as a variety of techniques for model checking, simulation, document generation etc. The core concept is to use transclusion technology to create unified technical information with an authoritative source.</p>
<p>OpenMBEE has a variety of open source projects supporting this pursuit as well as contributed open source models. The intent is that more open source models and model libraries will flourish as the community grows. Another distinctive quality is that the open source software on OpenMBEE includes plugins or extensions for commercial tools. This supports the idea to create a unified environment based on a variety of commodity software. OpenMBEE prefers a dual license: Apache 2.0 for code and Creative Commons Attribution 4.0 (CC BY 4.0) for media and content. Anyone is welcome to contribute; there are regular meetings online and face to face.</p>
<p>OpenMBEE software provides a platform for modeling that utilizes the Model Management System (MMS) that can be accessed from rich SysML desktop clients like MagicDraw, light-weight web-based client like View Editor, mathematical computation programs like Mathematica, and any other tool that can utilize RESTful web services. It provides infrastructure for versioning, workflow management, and access control. OpenMBEE software facilitates multi-tool and multi-repository integration across engineering, computing, and management disciplines. OpenMBEE software provides the core allowing tracking relations between heterogeneous data sources in a linked data architecture using transclusion technology. System models are constructed, queried and rendered following the view and viewpoint paradigm. The novel element being the use of transclusion structures to weave a digital fabric of references between models.</p>
""", "OpenMBEE is an open community built around an open source Model-Based Engineering Environment."),

    "impacts.html": inner("Impacts", """
<p>OpenMBEE has impacted the engineering of robotic spacecraft and large telescopes, demonstrating the approach of a model-based environment for large complex systems.</p>
<ul><li>Industry</li><li>Academia</li><li>Standards</li><li>Aerospace</li></ul>
<p>OpenMBEE software and models have been applied to several international projects. COMODO has been used for the ESO Very Large Telescope, the Very Large Telescope Interferometer, and the Extremely Large Telescope (ELT) control systems, generating production quality applications.</p>
<p>The ESO model libraries for instrumentation have been used on the ELT project for design and implementation of the instrument control system.</p>
<p>MMS, VE, and the MDKs have been used for JPL flight projects such as Mars2020, Europa Clipper, Europa Lander, Mars Sample Return, and Asteroid Redirect Retrieval Mission, creating and maintaining hundreds of engineering documents from models with millions of elements.</p>
<p>The Thirty Meter Telescope Observatory has been using MMS, VE, and MDKs for creating engineering documentation from executable SysML models. SERC used MMS, VE, and MDKs for its NAVAIR surrogate pilot project for sign-off handling of documents.</p>
""", "Where OpenMBEE has been applied: JPL flight projects, ESO telescopes, the Thirty Meter Telescope and more."),

    "numfocus.html": inner("NumFOCUS Project", """
<p>As of 2020 OpenMBEE is an official <a href="https://numfocus.org/" target="_blank" rel="noopener">NumFOCUS</a> project.</p>
<p>NumFOCUS is a nonprofit organization dedicated to supporting and maintaining open source projects. NumFOCUS provides a stable, independent, and professional home for the open source projects powering contemporary scientific inquiry and business processes. They aim to ensure that funding and resources are available to sustain projects in the scientific data stack over the long haul.</p>
<p>OpenMBEE is a <a href="https://numfocus.org/sponsored-projects" target="_blank" rel="noopener">NumFOCUS Sponsored Project</a>. NumFOCUS supports these projects by connecting them to the growing NumFOCUS community, providing elevated visibility through the organization and granting additional funding.</p>
<p>Fiscally sponsored projects, such as OpenMBEE, formally become part of NumFOCUS. NumFOCUS provides a number of services for fiscally sponsored projects, including financial administration, operational and legal support. Fiscally sponsored projects are also eligible to use NumFOCUS resources and infrastructure to help raise money for the project.</p>
<p><a class="btn primary" href="https://numfocus.org/donate-to-openmbee" target="_blank" rel="noopener">Donate to OpenMBEE</a></p>
""", "OpenMBEE is an official NumFOCUS fiscally sponsored project."),

    "partners.html": inner("Partners", f"""
<div class="partners-page">
<p class="lead-dark">OpenMBEE&rsquo;s mission is to provide an open source community for INCOSE and other systems engineering communities, and for NumFOCUS and other Python communities that engage in systems engineering.</p>
<div class="duo partner-mission">
  {panel('Systems engineering communities', '<p>For INCOSE and other systems engineering communities: an open place to build and share tools, models and practices for model-based systems engineering and digital engineering.</p>', heading_level=2, featured=False)}
  {panel('Python communities in systems engineering', '<p>For NumFOCUS and other Python communities that engage in systems engineering: an open place to connect scientific and engineering software with system models.</p>\n    <p class="links"><a href="https://github.com/Open-MBEE/sysmlv2-python-client" target="_blank" rel="noopener">SysML v2 Python client</a> <a href="https://github.com/Open-MBEE/airflow-provider-opensysml" target="_blank" rel="noopener">Airflow provider</a></p>', heading_level=2, featured=False)}
</div>

<h2>Our community core</h2>
<div class="partners">
  {organization_card('INCOSE', 'Who we aspire to support', description='The International Council on Systems Engineering is the professional home of the systems engineering community. OpenMBEE aspires to support INCOSE and its members with open source tools, models and practices for model-based systems engineering and digital engineering.', body_html='<ul><li>The <a href="https://workshops.openmbee.org" target="_blank" rel="noopener">OpenMBEE Workshop 2027</a> (February 3&ndash;5, 2027) takes place at INCOSE IW 2027 and at Caltech.</li><li>The Thirty Meter Telescope SysML model was built with an extension of INCOSE&rsquo;s Object-Oriented Systems Engineering Method (OOSEM).</li></ul>\n    <p class="links"><a href="https://www.incose.org/" target="_blank" rel="noopener">incose.org &rarr;</a></p>\n    <div class="partner-related">\n    <h4>Other systems engineering communities</h4>\n    <ul>\n      <li><a href="https://ieeesystemscouncil.org/" target="_blank" rel="noopener">IEEE Systems Council</a>: supports systems engineering and systems thinking across IEEE member societies, including the Systems, Man, and Cybernetics Society.</li>\n      <li><a href="https://ndia.org/divisions/systems-engineering" target="_blank" rel="noopener">NDIA Systems Engineering Division</a>: government and industry exchange on systems engineering for defense.</li>\n      <li><a href="https://www.isss.org/" target="_blank" rel="noopener">International Society for the Systems Sciences (ISSS)</a>: a community for systems theory, science and practice.</li>\n    </ul>\n    </div>', heading_level=3)}
  {organization_card('NumFOCUS', 'Fiscal Sponsor', description='NumFOCUS is the nonprofit open source foundation that sponsors OpenMBEE. Since 2020 OpenMBEE has been an official NumFOCUS Sponsored Project, which connects us to the NumFOCUS community and provides visibility and additional funding.', body_html='<ul><li>As a fiscally sponsored project, OpenMBEE receives financial administration, operational and legal support.</li><li><a href="https://numfocus.org/donate-to-openmbee" target="_blank" rel="noopener">Donate to OpenMBEE</a></li></ul>\n    <p class="links"><a href="https://numfocus.org/" target="_blank" rel="noopener">numfocus.org &rarr;</a> <a href="numfocus.html">OpenMBEE as a NumFOCUS project &rarr;</a></p>', heading_level=3)}
  {organization_card('OMG', 'A key standard we follow', website='https://www.omg.org/', link_text='omg.org', description='The Object Management Group develops the SysML v2 and KerML standards, and the SysML v2 API Services Specification, that OpenMBEE’s OpenSysML and Flexo MMS follow. OMG is among the key standards bodies we build on.', heading_level=3)}
</div>

<h2>Sponsors, contributors and research partners</h2>
<p>OpenMBEE is a community of engineering practitioners and software developers. Industry, research and academic organizations are welcome to take part.</p>
<h3>Contributing sponsors</h3>
<div class="sponsors">
  {organization_card('Dynamical Systems Group', 'Contributing Sponsor', website='https://www.dynamicalsystemsgroup.com/', link_text='Visit Dynamical Systems Group', description='Contributes time and code to OpenMBEE.', heading_level=4, metadata=True)}
  {organization_card('Planetary Utilities', 'Contributing Sponsor', website='https://planetaryutilities.com', link_text='Visit Planetary Utilities', description='Contributes time and code, and provides free hosted Flexo MMS and SysML v2 Web Modeler services for OpenMBEE members.', heading_level=4)}
</div>
<div class="duo">
  {panel('Industry contributors', '<p>Listings to come. To be listed, contact openmbee (at) openmbee.org.</p>', heading_level=3, featured=False)}
  {panel('Academic and research partners', '<h4><a href="https://sercuarc.org/" target="_blank" rel="noopener">Systems Engineering Research Center (SERC)</a></h4>\n    <p>A U.S. Department of Defense university-affiliated research center, led by Stevens Institute of Technology with a network of universities.</p>', heading_level=3, featured=False)}
</div>
<p class="links after"><a href="participate.html">Participate &rarr;</a> <a href="https://github.com/Open-MBEE" target="_blank" rel="noopener">Contribute on GitHub &rarr;</a> <a href="sponsors.html">Become a sponsor &rarr;</a></p>

<h2>Known applications on projects</h2>
<ul>
  <li><strong>JPL flight projects:</strong> MMS, View Editor and the MDKs have been used on Mars 2020, Europa Clipper, Europa Lander, Mars Sample Return and the Asteroid Redirect Retrieval Mission.</li>
  <li><strong>Thirty Meter Telescope:</strong> engineering documentation created from executable SysML models.</li>
  <li><strong>European Southern Observatory:</strong> COMODO has been used for control systems of the Very Large Telescope, its interferometer and the Extremely Large Telescope (ELT). ESO instrumentation model libraries have been used on the ELT.</li>
  <li><strong>NAVAIR surrogate pilot:</strong> the Systems Engineering Research Center (SERC) used MMS, View Editor and the MDKs for sign-off of documents.</li>
</ul>
<p><a href="impacts.html">More on impacts &rarr;</a></p>

<h2>Academic and commercial applications</h2>
<p>Use reported in community material from 2021 and 2022. It is a record of that time, not a statement of current use or endorsement.</p>
<div class="duo">
  {panel('Commercial', '<ul><li>Boeing: production use, including MBSE for commercial aircraft</li><li>Lockheed Martin: production use</li><li>Ford: pilot use</li></ul>', heading_level=3, featured=False)}
  {panel('Academic and research', '<ul><li>Georgia Tech: research and education</li><li>Stevens Institute of Technology and SERC: research and education</li></ul>', heading_level=3, featured=False)}
</div>

<h2>Open standards</h2>
<ul>
  <li><strong><a href="https://www.omg.org/" target="_blank" rel="noopener">OMG</a>:</strong> SysML v2, KerML and the SysML v2 API Services Specification, followed by OpenSysML and Flexo MMS.</li>
  <li><strong><a href="https://www.w3.org/" target="_blank" rel="noopener">W3C</a>:</strong> Flexo MMS stores models as RDF graphs and provides SPARQL and Graph Store Protocol endpoints.</li>
  <li><strong><a href="https://open-services.net/" target="_blank" rel="noopener">OSLC</a>:</strong> an OASIS Open Project whose lifecycle integration specifications build on W3C linked data. It includes a SysML v2 domain specification for linking system models with other lifecycle data.</li>
</ul>
</div>
""", "OpenMBEE communities, industry sponsors, research partners and open standards.", wide=True),

    "design-system.html": inner("Website design system", f"""
<p class="lead-dark">The shared foundations and components used across the OpenMBEE website.</p>
<p>Brand artwork and usage rules: <a href="brand.html">OpenMBEE brand guidelines</a>. Implementation guidance: <a href="docs/design-system.md">website design system documentation</a>.</p>
<p><a href="docs/contributing.md">Contributor examples and verification commands</a></p>
<h2>Typography and content</h2>
<p class="tag">ABeeZee Regular</p>
<h3>Section heading</h3>
<p>Use a clear heading hierarchy and short paragraphs. <a href="partners.html">Inline links</a> stay visibly underlined in body copy.</p>
<h2>Panels</h2>
<div class="duo">
  {panel('Standard panel', '<p>Group related information using the shared border, radius and padding.</p>', heading_level=3, featured=False)}
  {panel('Featured panel', '<p>Use the cyan border treatment sparingly for a primary resource.</p>', heading_level=3, featured=True)}
</div>
<h2>Organization cards</h2>
<div class="sponsors">
  {organization_card('Dynamical Systems Group', 'Contributing Sponsor', website='https://www.dynamicalsystemsgroup.com/', link_text='Visit Dynamical Systems Group', description='Contributes time and code to OpenMBEE.', heading_level=3)}
  {organization_card('Organization card pattern', 'Research partner', description='Use a relationship label, organization name, short description and descriptive link.', heading_level=3)}
</div>
<h2>Actions</h2>
<div class="join panel"><div class="cta"><a class="btn primary" href="participate.html">Participate</a><a class="btn ghost" href="partners.html">View partners</a></div></div>
<h2>Resource links</h2>
<div class="resources">{resource_card('Brand guidelines', 'Official colors, typography and logo usage.', 'brand.html', 'View guidelines')}{resource_card('Partners', 'A content page using the shared organization patterns.', 'partners.html', 'View partners')}</div>
""", "OpenMBEE website design system: shared typography, panels, organization cards and actions.", wide=True),

    "participate.html": inner("Participate", f"""
<p class="lead-dark">OpenMBEE is an open community, and anyone is welcome to join in. Here is where to talk with us, find the tools, and get your hands on the code.</p>
<h2>General community resources</h2>
<div class="resources">
  {resource_card('Google Group', 'The community discussion list for announcements and questions.', 'https://groups.google.com/u/2/a/openmbee.org/g/community', 'Join the list')}
  {resource_card('Slack', 'Real-time chat with the OpenMBEE community.', 'https://join.slack.com/t/openmbee/shared_invite/zt-32hx8t2yp-ffifkzTCY0EvelMtM~A48g', 'Join Slack')}
  {resource_card('Community calendar', 'Meetings and community events.', 'https://calendar.google.com/calendar/u/0?cid=Y19iMTMzNzdmMmU4Nzg2OWVhZTk0NjEyMzZkZmEyNmFkNDkwYWNjNWQ3MjE2ZjQ0ZWQ4ZWMzYzRkNzJlNTA5YmI1QGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20', 'View calendar')}
  {resource_card('Google Drive', 'Shared community files.', 'https://drive.google.com/drive/folders/1-0gZYOUMf-ht56co9OumzvWxhS2C90rC', 'Open folder')}
  {resource_card('YouTube', 'The OpenMBEE video channel.', 'https://www.youtube.com/channel/UCC4Ucy6P86ozz3pT01H7fmA', 'Watch')}
</div>
<h2>SysML developer resources</h2>
<p>OpenSysML is the SysML v2 focused part of the community. See the <a href="https://github.com/Open-MBEE/opensysml.github.io/wiki/OpenSysML-Wiki" target="_blank" rel="noopener">OpenSysML Wiki</a> for more.</p>
<div class="resources">
  {resource_card('OpenSysML Google Group', 'Discussion list for OpenSysML and SysML v2 development.', 'https://groups.google.com/u/2/a/openmbee.org/g/opensysml', 'Join the list')}
  {resource_card('Slack', 'OpenSysML shares the OpenMBEE Slack workspace.', 'https://join.slack.com/t/openmbee/shared_invite/zt-32hx8t2yp-ffifkzTCY0EvelMtM~A48g', 'Join Slack')}
  {resource_card('Starforge SysML v2 Web Modeler', 'A public instance of the SysML v2 Web Modeler to try.', 'https://sysml-public.starforge.app/', 'Try it')}
  {resource_card('Starforge Flexo MMS instance', 'An experimental Flexo MMS instance.', 'https://experimental.starforge.app/', 'Explore')}
</div>
<p><strong>Syside development licenses</strong> are offered to OpenMBEE members. See the <a href="https://github.com/Open-MBEE/open-mbee.github.io/wiki/OpenMBEE-Sponsors" target="_blank" rel="noopener">OpenMBEE Sponsors</a> page or contact openmbee (at) openmbee.org.</p>
<h2>Software developer resources</h2>
<div class="resources">
  {resource_card('GitHub', 'All OpenMBEE source code.', 'https://github.com/Open-MBEE', 'Browse the code')}
  {resource_card('Maven Central', 'Published Java artifacts.', 'https://search.maven.org/search?q=OpenMBEE', 'Search artifacts')}
  {resource_card('Docker Hub', 'Container images for OpenMBEE services.', 'https://hub.docker.com/u/openmbee', 'View images')}
  {resource_card('User guides', 'OpenMBEE documentation.', 'https://github.com/Open-MBEE/open-mbee.github.io/wiki/OpenMBEE-documentation', 'Read the guides')}
</div>
<h2>Related organizations</h2>
<p><a href="https://numfocus.org/project/openmbee" target="_blank" rel="noopener">NumFOCUS</a> &middot;
<a href="https://www.incose.org/" target="_blank" rel="noopener">INCOSE</a> &middot;
<a href="https://www.omg.org/sysml/" target="_blank" rel="noopener">OMG SysML</a> &middot;
<a href="partners.html">All partners</a></p>
""", "How to participate in OpenMBEE and OpenSysML: community channels, SysML developer resources and software developer resources.", wide=True),

    "sponsors.html": inner("Sponsors", f"""
<div class="sponsors-page">
<p class="lead-dark">Our sponsors support OpenMBEE through funding, hosting, fiscal stewardship, development time and code.</p>
<p>Thank you to the organizations helping sustain our open source community.</p>

<section class="sponsor-headline">
<h2>Foundation sponsor</h2>
{organization_card('Cognition', 'Headline / Program Sponsor', description='Our highest workshop sponsorship tier. Thank you to Cognition for supporting the 2027 OpenMBEE Workshop.', heading_level=3)}
</section>
<div class="sponsors">
<section>
<h2>Host sponsor</h2>
{organization_card('Caltech CTME', 'Host Sponsor', heading_level=3)}
</section>
<section>
<h2>Fiscal sponsor</h2>
{organization_card('NumFOCUS', 'Fiscal Sponsor', description='Provides fiscal sponsorship, including financial administration, operational and legal support for OpenMBEE.', website='https://numfocus.org/', link_text='Visit NumFOCUS', heading_level=3, body_html='<p><a href="numfocus.html">About our fiscal sponsorship &rarr;</a></p>')}
</section>
</div>
<section>
<h2>Contributing sponsors</h2>
<p>Recognizing the organizations that give their time and code to OpenMBEE.</p>
<div class="sponsors">
{organization_card('Planetary Utilities', 'Contributing Sponsor', description='Contributes time and code, and hosts free Flexo MMS and SysML v2 Web Modeler services for OpenMBEE members.', website='https://planetaryutilities.com', link_text='Visit Planetary Utilities', heading_level=3, body_html='<p>See the <a href="participate.html">Participate</a> page for available services.</p>')}
{organization_card('Dynamical Systems Group', 'Contributing Sponsor', description='Contributes time and code to OpenMBEE.', website='https://www.dynamicalsystemsgroup.com/', link_text='Visit Dynamical Systems Group', heading_level=3)}
</div>
</section>
<section>
<h2>License sponsor</h2>
{organization_card('Sensmetry / Syside', 'License Sponsor', website='https://sensmetry.com/syside/', link_text='Visit Syside', description='Provides SysML v2 development licenses to OpenMBEE members, on the condition that the resulting artifacts, such as code and models, are contributed to OpenMBEE under the Apache 2.0 license.', heading_level=3)}
</section>
<section>
<h2>Sponsor the 2027 workshop</h2>
<p>February 3&ndash;5, 2027 &middot; Caltech, Pasadena, California. The workshop centers on SysML v2 as a capability for Open Source Systems Engineering.</p>
<div class="resources">
{panel('Foundation · $10,000', '<p>Program sponsorship with prominent logo placement across web, social, email and pre-event communications. Printed signage and table and swag opportunities on Thursday and Friday.</p><p>Recognition at Wednesday&rsquo;s reception and the start of Thursday and Friday. Only Foundation sponsors receive reception recognition.</p>', featured=True)}
{panel('Steward · $7,500', '<p>Lunch sponsorship with second-tier logo placement, signage near lunch and verbal recognition at lunch. Table and swag opportunities on Thursday and Friday.</p>')}
{panel('Champion · $5,000', '<p>Breakfast sponsorship with second-tier logo placement, signage near breakfast and verbal recognition at breakfast. No table or swag benefits.</p>')}
{panel('Advocate · $2,500', '<p>All-day coffee break sponsorship with second-tier logo placement, signage near coffee and verbal recognition at coffee breaks. No table or swag benefits.</p>')}
</div>
<h3>Become a Friend &middot; $500 and over</h3>
<p>Gifts of $500 or more earn Donor status with third-tier logo placement on our website. No print, verbal or table benefits.</p>
<p>For workshop sponsorship opportunities and custom partnerships, email <a href="mailto:events@openmbee.org">events@openmbee.org</a>.</p>
</section>
</div>
""", "OpenMBEE sponsors: Cognition, Caltech CTME, NumFOCUS, Planetary Utilities, Dynamical Systems Group and Sensmetry/Syside.", wide=True),

    "code-of-conduct.html": inner("Code of Conduct", """
<p>OpenMBEE participants and leadership both fully support a culture of professional courteous treatment and respect.</p>
<h2>OpenMBEE Code of Conduct</h2>
<p>OpenMBEE has adopted the NumFOCUS code of conduct.</p>
<p>Be kind to others. Do not insult or put down others. Behave professionally. Remember that harassment and sexist, racist, or exclusionary jokes are not appropriate for NumFOCUS.</p>
<p>All communication should be appropriate for a professional audience including people of many different backgrounds. Sexual language and imagery is not appropriate.</p>
<p>NumFOCUS is dedicated to providing a harassment-free community for everyone, regardless of gender, sexual orientation, gender identity and expression, disability, physical appearance, body size, race, or religion. We do not tolerate harassment of community members in any form.</p>
<p>Thank you for helping make this a welcoming, friendly community for all.</p>
<p>More information can be found here: <a href="https://numfocus.org/code-of-conduct" target="_blank" rel="noopener">NumFOCUS Code of Conduct</a></p>
<h2>OpenMBEE Contributor Code of Conduct</h2>
<p>OpenMBEE has adopted the Contributor Covenant. More information can be found here: <a href="https://www.contributor-covenant.org" target="_blank" rel="noopener">Contributor Covenant</a></p>
""", "OpenMBEE community code of conduct."),

    "governance.html": inner("Governance", """
<p>OpenMBEE governance document: <a href="https://docs.google.com/document/d/130xswMFFdBJ9vFUSH6iEjKcPN1NAsBdcKJAZjsTGYxM" target="_blank" rel="noopener">Governance</a></p>
""", "OpenMBEE governance."),

    "leadership.html": inner("Leadership", """
<p>The OpenMBEE Leadership Team meets regularly to guide the OpenMBEE community and manage the release of its open source products.</p>
<p>For more information, contact <a href="mailto:openmbee@gmail.com">openmbee@gmail.com</a></p>
""", "OpenMBEE leadership team."),

    "licenses.html": inner("Licenses", LICENSES_HTML, "OpenMBEE license standard: Apache 2.0 for code, CC BY 4.0 for media and content, with recommended marking.", wide=True),
}

# Awards content uses the shared inner-page template and components.
PAGES["awards.html"] = inner("Awards", f"""
<p class="lead-dark">The OpenMBEE awards recognize the people who build and sustain our open source community for INCOSE and other systems engineering communities, and for NumFOCUS and other Python communities engaged in systems engineering.</p>
<h2>Community recognition</h2>
<h3>OpenMBEE Fellow</h3>
<p>The community&rsquo;s highest recognition, for sustained and significant contributions to OpenMBEE and its mission. Fellow is a lifelong designation: once named, a Fellow keeps the title. Fellows are recognized in the independent <a href="fellows.html">OpenMBEE Fellows directory</a>.</p>
<h3>OpenMBEE Pioneer</h3>
<p>Recognizes people who opened new ground for OpenMBEE, whether through a foundational contribution, a new capability, or a new way of applying open source to digital engineering.</p>
<h3>OpenMBEE Outstanding Contributor</h3>
<p>Recognizes exceptional contributions to the community, such as code, MDKs, documentation, community support, workshops and applications of OpenMBEE.</p>
<h2>How to nominate</h2>
<p>Nomination details, including who may nominate, how to submit and the deadline, will be posted here. Questions can go to openmbee (at) openmbee.org.</p>
<h2>Selection and recognition</h2>
<p>Awards are presented in person at the OpenMBEE workshop. Follow the recipient pages below for announcements and the awards archive.</p>
<h2>Recipients</h2>
<div class="resources">
{resource_card('2027 awardees', 'Recipients are pending announcement.', 'awards-2027.html', 'View 2027 awardees')}
{resource_card('Past awardees', 'An archive of previous years is being prepared.', 'awards-history.html', 'View past awardees')}
{resource_card('OpenMBEE Fellows', 'A lifelong designation, recognized independently of annual awards.', 'fellows.html', 'View Fellows')}
</div>
""", "OpenMBEE awards: Fellows, Pioneers and Outstanding Contributors.")

PAGES["awards-2027.html"] = inner("2027 Awardees", """
<p class="lead-dark">The 2027 OpenMBEE awardees will be announced here.</p>
<h2>OpenMBEE Pioneer</h2>
<p>To be announced.</p>
<h2>OpenMBEE Outstanding Contributor</h2>
<p>To be announced.</p>
<h2>OpenMBEE Fellows</h2>
<p>Fellow is a lifelong designation. Fellow announcements and the permanent directory will appear on the independent <a href="fellows.html">OpenMBEE Fellows page</a>.</p>
<p class="links"><a href="awards.html">About the awards</a> &middot; <a href="awards-history.html">Past awardees</a></p>
""", "2027 OpenMBEE awardees: recipients to be announced.")

PAGES["awards-history.html"] = inner("Past Awardees", """
<p class="lead-dark">This page will recognize OpenMBEE Pioneer and Outstanding Contributor recipients from previous years.</p>
<h2>Awards archive</h2>
<p>Past awardee records are being prepared and will be added here by year.</p>
<p>For the permanent directory of lifelong Fellows, visit <a href="fellows.html">OpenMBEE Fellows</a>.</p>
<p class="links"><a href="awards.html">About the awards</a> &middot; <a href="awards-2027.html">2027 awardees</a></p>
""", "OpenMBEE past awardees: an archive of recipients by year is being prepared.")

PAGES["fellows.html"] = inner("OpenMBEE Fellows", """
<p class="lead-dark">OpenMBEE Fellow is the community&rsquo;s highest recognition, honoring sustained and significant contributions to OpenMBEE and its mission.</p>
<p>Fellow is a lifelong designation. Once named, a Fellow keeps the title. This permanent directory is independent of the annual awards pages.</p>
<h2>Fellows directory</h2>
<p>Fellows will be listed here as they are announced.</p>
<p class="links"><a href="awards.html">About OpenMBEE recognition</a> &middot; <a href="awards-2027.html">2027 awardees</a> &middot; <a href="awards-history.html">Past awardees</a></p>
""", "OpenMBEE Fellows: lifelong recognition for sustained and significant contributions.")

PAGES["index.html"] = page("Home", HOME,
    "OpenMBEE: an open source model hub (MMS), tool integrations (MDKs) and an open SysML v2 implementation (OpenSysML) for digital engineering.", "home")



PAGES["brand.html"] = page("Brand Guidelines", make_brand(),
    "OpenMBEE brand guidelines: logos, icon, clear zone, colours, typography and downloadable logo files.",
    "brand-page")

PAGES["opensysml-brand.html"] = page("OpenSysML Brand Guidelines", make_opensysml_brand(),
    "OpenSysML brand guidelines: badge, DocGen Language lockup, clear space, colours, typography and downloadable files.",
    "brand-page")

PAGES["workshop-brand.html"] = page("Workshop Brand Guidelines", make_workshop_brand(),
    "OpenMBEE Workshop 2027 brand guidelines: INCOSE IW and Caltech badges, clear space, colours, typography and downloadable files.",
    "brand-page")


def main():
    for name, content in PAGES.items():
        (ROOT / name).write_text(content, encoding="utf-8")
        print("wrote", name)
    (ROOT / ".nojekyll").write_text("")


if __name__ == "__main__":
    main()
