# Generated for InTalent legal acceptance evidence.
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('usuarios', '0014_notificacion'),
    ]

    operations = [
        migrations.CreateModel(
            name='EvidenciaAceptacionLegal',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('usuario_id_respaldo', models.CharField(max_length=64)),
                ('correo_respaldo', models.EmailField(max_length=254)),
                ('fecha_hora', models.DateTimeField(auto_now_add=True)),
                ('zona_horaria', models.CharField(default='America/Bogota', max_length=64)),
                ('ip_cliente', models.GenericIPAddressField(blank=True, null=True)),
                ('user_agent', models.CharField(blank=True, max_length=1000)),
                ('version_terminos', models.CharField(default='1.0', max_length=20)),
                ('version_privacidad', models.CharField(default='1.0', max_length=20)),
                ('acepto_terminos', models.BooleanField(default=False)),
                ('autorizo_datos', models.BooleanField(default=False)),
                ('url_origen', models.URLField(blank=True, max_length=500)),
                ('usuario', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='aceptaciones_legales', to='usuarios.usuario')),
            ],
            options={
                'verbose_name': 'Evidencia de aceptación legal',
                'verbose_name_plural': 'Evidencias de aceptación legal',
                'ordering': ['-fecha_hora'],
            },
        ),
    ]
