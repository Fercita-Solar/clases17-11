#grupos: 2 
#usuarios: 5 (user cliene ver solo sus datos y nada mas, user gestor ver todo lo de su grupo, user admin ver todo)
#los grupos tiene una serie de permisos que son distintos sobre la tablas, hacerlo en el codigo(backend)
#si el grupo no existe hay que crearlo
#donde esta la logica de permisos? en views.py!!!!
#primero crear grupo, luego un usuario y despues asignarlo el grupo

# Create your views here.
from django.core.mail import send_mail
form django.http import HttpResponse

def enviar_correo(request):