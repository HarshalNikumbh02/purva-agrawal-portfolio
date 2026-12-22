from django.utils.cache import patch_cache_control

PUBLIC_PAGES = {"home", "work", "project", "about", "resume", "sitemap", "robots"}


class PublicPageCache:
    """Lets the CDN keep public pages for a few minutes, so they open quickly even when the server has been idle.

    Anyone signed in to the admin, and every page with a form, always gets a fresh copy.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        match = request.resolver_match
        if (request.method in {"GET", "HEAD"} and response.status_code == 200 and match
                and match.url_name in PUBLIC_PAGES and not request.COOKIES and not response.cookies):
            patch_cache_control(response, public=True, max_age=0, s_maxage=300, stale_while_revalidate=86400)
            if "Vary" in response:
                response["Vary"] = "Accept-Encoding"
        return response
