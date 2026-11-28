# Auditoría técnica, privacidad y activos visuales de InTalent

Fecha de revisión: 28 de noviembre de 2026. Esta revisión es técnica y documental; no constituye concepto jurídico ni certificación de cumplimiento.

## Cambios realizados
- Sesiones: 300 segundos, guardado por solicitud y cookie de sesión al cerrar navegador.
- Script de inactividad de 5 minutos incorporado en las plantillas autenticadas.
- Vistas y rutas públicas para Términos y Condiciones y Política de Tratamiento de Datos.
- Dos consentimientos separados y obligatorios en registro, validados en navegador y servidor.
- Evidencia de aceptación con snapshots de usuario/correo, IP, User-Agent, versiones, fecha/huso horario America/Bogota y URL.
- Evidencia protegida contra edición/eliminación desde modelo y Django Admin.
- Validación backend de contraseña usando AUTH_PASSWORD_VALIDATORS.
- Divulgación visible de comisión del 10% en resultados y publicación de servicios.

## Activos visuales detectados
| Ruta | Tipo/origen detectado | Observación de derechos |
|---|---|---|
| `static/img/hero-inicio.webp` | Imagen local servida por `{% static %}` | Verificar autor/licencia y conservar soporte de licencia o generación |
| `usuarios/static/img/hero-inicio.webp` | Imagen local duplicada en static de app | Archivo distinto del anterior; confirmar cuál se sirve y licencia |
| `media/usuarios/ChatGPT_Image_27_may_2026_04_38_36_p.m..png` | Archivo local cargado a media; nombre sugiere generación con IA | El nombre no prueba titularidad; conservar registro de generación/condiciones |
| `media/usuarios/Gemini_Generated_Image_jlfta3jlfta3jlft.png` | Archivo local cargado a media; nombre sugiere generación con IA | Verificar procedencia y condiciones de uso |
| `media/usuarios/Captura_de_pantalla_2026-06-08_143615.png` | Archivo local cargado a media | Revisar si contiene material de terceros |
| `media/usuarios/Captura_de_pantalla_2026-06-30_104912.png` | Archivo local cargado a media | Revisar si contiene material de terceros |
| `media/usuarios/Captura_de_pantalla_2026-07-25_170818.png` | Archivo local cargado a media | Revisar si contiene material de terceros |
| `media/usuarios/1000895222.jpg` | Archivo local cargado a media | Identificar titular y autorización de imagen |
| `media/usuarios/taz.jpg` | Archivo local cargado a media | Identificar titular y autorización de imagen |
| `templates/inicio.html` y `templates/perfil.html` | `<img>` dinámicos `{{ usuario.foto.url }}` | Fotografías de perfil almacenadas en media/Cloudinary; obtener autorización de los titulares |
| `templates/buscar_servicios.html`, `mis_solicitudes.html`, `solicitudes_recibidas.html`, `calificaciones.html`, `ver_calificaciones.html`, `ofrecer_servicio.html` | `<img>` dinámicos de foto de usuario | No son activos estáticos: provienen de archivos de perfil |
| `templates/registro.html` y `templates/login.html` | SVG inline para mostrar/ocultar contraseña | Código vectorial inline; verificar autoría del código si fue copiado de terceros |
| `templates/inicio.html` | Emojis Unicode usados como iconografía | No se detectó biblioteca externa de iconos |
| `static/css/intalent-ui.css`, `usuarios/static/css/intalent-ui.css` | `background-image` de gradientes CSS y reglas `none` | No se detectaron imágenes externas en background-image |

No se detectaron URLs externas de imágenes en HTML/CSS/JS. Se detectaron 5 bloques SVG inline. El inventario identifica rutas y procedencia técnica, pero no puede acreditar por sí solo la titularidad legal de cada imagen.

## Hallazgos de cumplimiento y pendientes
1. El registro inicial crea clientes; la activación de profesional ahora vuelve a solicitar los dos consentimientos y agrega una segunda evidencia.  La activación de Profesional es posterior; el consentimiento se recoge al crear la cuenta. Si se crea un flujo de registro profesional independiente, debe reutilizar ambos consentimientos y guardar evidencia.
2. La comisión del 10% se descuenta del valor del Profesional según la lógica de liquidación existente. Se agregó aviso en búsqueda/publicación, pero debe confirmarse que el precio final y comisión se muestran también en la pantalla de confirmación de cada solicitud antes de que el Cliente acepte.
3. Hallazgo crítico de pagos: `pagar_deuda` pone el saldo del Profesional en cero al recibir un POST, sin validar comprobante ni confirmación de pasarela. No debe tratarse como un pago real ni usarse en producción con dinero real hasta integrar y verificar un medio de pago y guardar su referencia/resultado. El sistema no tiene un módulo PQRS ni datos de contacto legal reales. Completar los campos de los documentos y habilitar el canal indicado.
4. Varias operaciones de negocio existentes (por ejemplo, solicitar/cancelar/confirmar solicitudes y cambios de estado) deben revisarse para asegurar que las mutaciones se hagan exclusivamente por POST con CSRF, no mediante enlaces GET. No se reescribieron para evitar alterar flujos funcionales fuera del alcance.
5. La evidencia se hace inmutable a través de la capa Django y del Admin. Un administrador de base de datos con privilegios directos aún podría alterar registros; para mayor fuerza probatoria considerar permisos de base de datos separados, bitácora externa append-only y/o sellado criptográfico.
6. La IP usa el primer valor de `HTTP_X_FORWARDED_FOR`, con fallback a `REMOTE_ADDR`. Verificar en Render que la cabecera sea establecida por el proxy y no aceptar cabeceras arbitrarias desde clientes directos.
7. El sitio debe publicar información completa del proveedor/intermediario, dirección/canales de atención, condiciones de pagos, garantías, cancelaciones, reembolsos y facturación según el flujo real.
8. La política describe categorías de datos y proveedores tecnológicos. Completar contratos de transmisión/transferencia internacional con Render, Neon, Cloudinary y cualquier proveedor adicional.
9. Confirmar controles de acceso a mensajes, teléfonos, correos y fotos; revisar permisos de Cloudinary y URLs públicas.
10. Definir periodos concretos de conservación por categoría, procedimiento de incidentes y responsables de consultas/reclamos.
11. Revisar legalmente la aplicabilidad del retracto, reversión del pago y garantías para cada modalidad de servicio. Los derechos irrenunciables no pueden excluirse por contrato.

## Variables que deben diligenciarse
- `[NOMBRE_O_RAZON_SOCIAL]`
- `[NIT_O_CC]`
- `[CORREO_NOTIFICACIONES]`
- `[CIUDAD]`
- `[CANAL_PQRS]`
- `[FECHA_VIGENCIA]`

## Despliegue
La migración nueva es `usuarios/migrations/0015_evidenciaaceptacionlegal.py`. En despliegue ejecutar `python manage.py migrate`. No se modificaron variables de entorno, motores de base de datos ni configuración de Render/Neon.
