from django.db import models


class Usuario(models.Model):
    TIPO_USUARIO = [
        ('cliente', 'Cliente'),
        ('profesional', 'Profesional'),
    ]

    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    foto = models.ImageField(
        upload_to='usuarios/',
        null=True,
        blank=True
    )
    contraseña = models.CharField(max_length=128, null=True, blank=True)
    tipo_usuario = models.CharField(max_length=20,choices=TIPO_USUARIO)
    es_profesional = models.BooleanField(default=False)
    estado_profesional = models.CharField(max_length=20,choices=[
            ('activo', 'Activo'),
            ('bloqueado', 'Bloqueado'),
    ],
    default='activo'
    )

    saldo_pendiente = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Servicio(models.Model):

    CATEGORIAS = [
    ('plomeria', 'Plomería'),
    ('electricidad', 'Electricidad'),
    ('tecnologia', 'Tecnología'),
    ('limpieza', 'Limpieza'),
    ('mascotas', 'Mascotas'),
    ('abogados', 'Abogados'),
    ('construccion', 'Construcción'),
]

    categoria = models.CharField(
    max_length=30,
    choices=CATEGORIAS
)

    nombre = models.CharField(max_length=100)

    descripcion = models.TextField()

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    profesional = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.nombre

    
class Solicitud(models.Model):

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('aceptada', 'Aceptada'),
        ('rechazada', 'Rechazada'),
        ('finalizada', 'Finalizada'),
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
    ]

    cliente = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='solicitudes_realizadas'
    )

    servicio = models.ForeignKey(
        Servicio,
        on_delete=models.CASCADE,
        related_name='solicitudes'
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='pendiente'
    )

    precio_acordado = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    comision_in_talent = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    valor_profesional = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    estado_pago = models.CharField(
        max_length=20,
        choices=[
            ('pendiente', 'Pendiente'),
            ('pagado', 'Pagado'),
        ],
        default='pendiente'
    )

    referencia_pago = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    fecha_solicitud = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Solicitud de {self.cliente} - {self.servicio}"

class Mensaje(models.Model):
    solicitud = models.ForeignKey(
        Solicitud,
        on_delete=models.CASCADE,
        related_name='mensajes'
    )

    remitente = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='mensajes_enviados'
    )

    contenido = models.TextField()

    fecha_envio = models.DateTimeField(
        auto_now_add=True
    )

    leido = models.BooleanField(
        default=False
    )

    def __str__(self):
        return f"Mensaje de {self.remitente} - Solicitud {self.solicitud.id}"
    

class Notificacion(models.Model):

    TIPOS = [
        ('solicitud', 'Nueva solicitud'),
        ('aceptada', 'Solicitud aceptada'),
        ('rechazada', 'Solicitud rechazada'),
        ('finalizada', 'Servicio finalizado'),
        ('confirmada', 'Servicio confirmado'),
    ]

    destinatario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='notificaciones_recibidas'
    )

    solicitud = models.ForeignKey(
        Solicitud,
        on_delete=models.CASCADE,
        related_name='notificaciones',
        null=True,
        blank=True
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPOS
    )

    titulo = models.CharField(max_length=150)

    mensaje = models.TextField()

    leida = models.BooleanField(default=False)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo


class RecuperacionContraseña(models.Model):

    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE
    )

    token = models.CharField(
        max_length=128,
        unique=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    usado = models.BooleanField(
        default=False
    )

    def __str__(self):
        return f"Recuperación de contraseña - {self.usuario.correo}"



class EvidenciaAceptacionLegalQuerySet(models.QuerySet):
    def update(self, **kwargs):
        raise ValueError('La evidencia legal es inmutable.')

    def delete(self):
        raise ValueError('La evidencia legal es inmutable.')

    def bulk_update(self, objs, fields, **kwargs):
        raise ValueError('La evidencia legal es inmutable.')


class EvidenciaAceptacionLegal(models.Model):
    """Registro probatorio de aceptación. Los registros no se editan ni eliminan."""

    objects = EvidenciaAceptacionLegalQuerySet.as_manager()

    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='aceptaciones_legales'
    )
    usuario_id_respaldo = models.CharField(max_length=64)
    correo_respaldo = models.EmailField(max_length=254)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    zona_horaria = models.CharField(max_length=64, default='America/Bogota')
    ip_cliente = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=1000, blank=True)
    version_terminos = models.CharField(max_length=20, default='1.0')
    version_privacidad = models.CharField(max_length=20, default='1.0')
    acepto_terminos = models.BooleanField(default=False)
    autorizo_datos = models.BooleanField(default=False)
    url_origen = models.URLField(max_length=500, blank=True)

    class Meta:
        verbose_name = 'Evidencia de aceptación legal'
        verbose_name_plural = 'Evidencias de aceptación legal'
        ordering = ['-fecha_hora']

    def save(self, *args, **kwargs):
        if self.pk and type(self).objects.filter(pk=self.pk).exists():
            raise ValueError('La evidencia legal es inmutable.')
        if not (self.acepto_terminos and self.autorizo_datos):
            raise ValueError('Se requieren ambas aceptaciones.')
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ValueError('La evidencia legal es inmutable.')

    def __str__(self):
        return f'{self.correo_respaldo} - {self.fecha_hora}'


class TokenMovil(models.Model):
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='tokens_moviles'
    )

    token_hash = models.CharField(
        max_length=64,
        unique=True,
        db_index=True
    )

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_expiracion = models.DateTimeField()

    fecha_revocacion = models.DateTimeField(
        null=True,
        blank=True
    )

    ultimo_uso = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = 'Token móvil'
        verbose_name_plural = 'Tokens móviles'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f'Token móvil de {self.usuario.correo}'
