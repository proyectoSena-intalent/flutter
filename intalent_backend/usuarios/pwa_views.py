from django.conf import settings
from django.http import FileResponse
from pathlib import Path


def service_worker(request):
    archivo = Path(settings.BASE_DIR) / 'static' / 'pwa' / 'service-worker.js'

    response = FileResponse(
        open(archivo, 'rb'),
        content_type='application/javascript'
    )

    response['Service-Worker-Allowed'] = '/'
    response['Cache-Control'] = 'no-cache'

    return response