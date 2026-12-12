import logging

from django.apps import AppConfig
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver

# logger = logging.getLogger("todos.security")


class TodosConfig(AppConfig):
    name = "todos"


#    def ready(self):
#        @receiver(user_logged_in)
#        def _ok(sender, request, user, **kw):
#            username = user.username
#            ip = request.META.get("REMOTE_ADDR")
#            logger.info(f"Login successful for user {username} from IP {ip}")
