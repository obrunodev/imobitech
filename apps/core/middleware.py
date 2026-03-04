from django.utils import translation
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings


class LanguageDetectionMiddleware(MiddlewareMixin):
    """
    Middleware to detect user's preferred language from browser
    and set it as the active language.
    """
    
    def process_request(self, request):
        # Check if language is already set in cookie
        language = request.COOKIES.get('django_language')
        
        if not language:
            # Detect from browser Accept-Language header
            accept_language = request.META.get('HTTP_ACCEPT_LANGUAGE', '')
            if accept_language:
                # Parse Accept-Language header
                languages = [lang.split(';')[0].strip() 
                           for lang in accept_language.split(',')]
                
                # Try to match with supported languages
                for lang in languages:
                    # Check exact match
                    if lang in [code for code, name in settings.LANGUAGES]:
                        language = lang
                        break
                    # Check partial match (e.g., 'en' matches 'en-us')
                    for supported_code, _ in settings.LANGUAGES:
                        if lang.lower() == supported_code.split('-')[0].lower():
                            language = supported_code
                            break
                    if language:
                        break
        
        # Fallback to default language
        if not language:
            language = settings.LANGUAGE_CODE
        
        # Activate the language
        translation.activate(language)
        request.LANGUAGE_CODE = language
        
        return None
