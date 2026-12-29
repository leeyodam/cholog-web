"""Google Analytics and search-console verification shared by site generators."""

GA_SNIPPET = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-48VTQT9CQ1"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-48VTQT9CQ1');
</script>"""

VERIFICATION = """<meta name="google-site-verification" content="y9plwubzi4TjYlplxysjq50d3n6Mb0oeS6f4jLbKw7I" />
<meta name="naver-site-verification" content="469b72c27e1fb8134f62780f0ba04bb51493ebd7" />"""
