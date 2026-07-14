# PRD — Web "El Rincón de Gredos"

Casa rural · Navaluenga, Ávila (Sierra de Gredos) · 6 habitaciones
Propietaria: Laura Sánchez

## 1. Resumen

Sitio web de presentación y captación de reservas para una casa rural de 6 habitaciones
gestionada por su propietaria en solitario. La web debe transmitir la identidad definida en
[Brand_Book.md](Brand_Book.md) (cercana, auténtica, rústica) y facilitar que el huésped
encuentre lo que necesita para decidirse a reservar, en móvil, en pocos toques.

## 2. Objetivo del proyecto

Laura gestiona hoy toda la relación con el huésped a mano (WhatsApp, libreta, PDFs editados
en Word). La web es la puerta de entrada de ese proceso: su función es **presentar la casa
con la calidad suficiente para generar confianza y consultas/reservas cualificadas**, reduciendo
las preguntas repetitivas (precios, disponibilidad, cómo llegar) que hoy responde una a una.

Objetivos concretos:
- Transmitir la identidad de marca (cercanía + entorno de Gredos) mejor que Booking/Airbnb.
- Mostrar las 6 habitaciones con detalle suficiente para que el huésped elija sin llamar.
- Convertir visitas en consultas de reserva a través de un formulario de contacto claro.
- Servir de base sobre la que, en fases futuras, se conecte la automatización de reservas,
  cobro de señal, instrucciones de llegada y solicitud de reviews (ver §8).

## 3. Público objetivo (hipótesis a validar con Laura)

Parejas y familias de zonas urbanas (Madrid, Ávila) que buscan desconexión en la naturaleza,
senderismo por Sierra de Gredos y una experiencia auténtica de casa rural — no un hotel
estándar. Reservan mayoritariamente desde el móvil, con antelación corta-media (días/semanas).
> **Validar con Laura:** ¿coincide este perfil con quién reserva hoy? ¿Hay perfil recurrente
> (ej. familias con niños, parejas, grupos de amigos, mascotas)?

## 4. Identidad de marca

Se sigue íntegramente [Brand_Book.md](Brand_Book.md): paleta (azul petróleo, crudo hueso,
verde bosque, terracota, dorado), tipografía serif artesanal + sans humanista, tono cercano
y sensorial, fotografía con luz natural y foco en la Sierra de Gredos.

## 5. Estructura del sitio (sitemap)

Navegación de una sola página (single-page scroll) con 5 secciones, pensada mobile-first:

1. **Portada** — foto grande de la casa/entorno + frase de bienvenida + botón "Reservar/Contactar".
2. **Habitaciones** — las 6 habitaciones con foto, nombre, breve descripción y detalle (aforo, cama, vistas).
3. **Galería** — mosaico de fotos de la casa, interiores y entorno (jardín, valle, sierra).
4. **Entorno / Experiencias** — qué hacer alrededor (senderismo, naturaleza, pueblos cercanos), apoyado en fotos de paisaje.
5. **Contacto** — formulario de consulta/reserva (fechas, nº huéspedes, mensaje) + datos de contacto directo (WhatsApp/teléfono).

## 6. Contenido y funcionalidad por sección

### 6.1 Portada
- Foto hero a pantalla completa (`hotel.png` o `entorno.png` como candidatas).
- Frase de bienvenida — propuesta a validar: *"Donde el silencio de Gredos se convierte en tu refugio"*.
- CTA principal fijo/sticky en móvil hacia el formulario de contacto.

### 6.2 Habitaciones
- Tarjeta por habitación: foto, nombre propio (no solo "Habitación 1"), capacidad, tipo de cama, vistas, 2-3 líneas de descripción sensorial (tono Brand Book).
- Solo hay fotos de referencia para 3 de las 6 habitaciones (`habitacion_01/02/03.png`) — **pendiente**: fotos y nombres de las 3 restantes.

### 6.3 Galería
- Grid responsive de imágenes (casa, detalles, entorno), con las fotos ya disponibles en `Imagenes/`.
- Sin lightbox complejo en MVP; ampliar imagen al tocar.

### 6.4 Entorno / Experiencias
- Bloques cortos: naturaleza/senderismo en Gredos, pueblo de Navaluenga, desconexión/tranquilidad.
- Apoyo visual con `paisaje.png` / `entorno.png`.
- **Pendiente de Laura:** lista real de actividades/rutas recomendadas cerca de la casa.

### 6.5 Contacto
- Formulario: nombre, email/teléfono, fechas deseadas, nº personas, mensaje.
- Envío a email de Laura (mínimo viable) — dejar el formulario preparado para conectarse
  más adelante al sistema de automatización de reservas (§8).
- Enlace directo a WhatsApp como alternativa (coherente con cómo trabaja Laura hoy).

## 7. Requisitos técnicos

- **Mobile-first**: diseño y pruebas priorizando móvil; escritorio como mejora progresiva.
- Sitio ligero y rápido (imágenes optimizadas — las actuales en `Imagenes/` pesan varios MB
  y deberán comprimirse antes de publicar).
- SEO local básico: título/meta con "casa rural Navaluenga Ávila Sierra de Gredos", datos
  estructurados de alojamiento si el stack lo permite fácilmente.
- Stack de desarrollo y hosting: **pendiente de decidir** (Vercel aparece en los enlaces de
  referencia del proyecto como opción de despliegue).

## 8. Fuera de alcance de este PRD (fases futuras)

Según los objetivos de negocio de Laura, más allá de esta web habrá que resolver (no incluido
en esta fase de construcción del sitio):
- Motor de reservas con disponibilidad real y cobro de señal online.
- Envío automático de instrucciones de llegada.
- Solicitud automática de reviews tras la estancia.
- Reactivación de huéspedes anteriores.

El formulario de contacto (§6.5) se diseña para poder engancharse a este sistema cuando exista,
sin necesidad de rehacer la web.

## 9. Métricas de éxito (MVP)

- La web carga y se ve correctamente en móvil en <3s.
- Laura puede enviar el enlace de la web en vez de fotos sueltas por WhatsApp cuando le preguntan por la casa.
- El formulario de contacto llega de forma fiable a su email/WhatsApp.

## 10. Preguntas abiertas / decisiones pendientes

- Fotos y nombres de las 3 habitaciones que faltan.
- Actividades/experiencias reales del entorno (lista definitiva).
- Dominio y hosting definitivos.
- Idioma(s): ¿solo español o también inglés (turismo internacional)?
- Frase de bienvenida definitiva (propuesta en §6.1 a confirmar).
