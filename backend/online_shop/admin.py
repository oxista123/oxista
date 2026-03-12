from django.apps import apps
from django.comntrib import admin 

app = apps.get_app_config('online_shop')
for model_name, model in app.models.items():
    admin.site.register(model)