# Kit de diapositivas para Claude.ai – Medicina UCSG (amiga de sbx)

Para una persona sin Claude Code ni conocimientos de IA: se sube a un **Proyecto de claude.ai**.

- Entregable: `entregables/Kit_Diapositivas_Medicina_UCSG.zip` (≈5 MB).
- Fuente del kit (editable): `kit/Kit_Diapositivas_Medicina/`
  - `1_LEEME_PRIMERO.pdf` – guía paso a paso (fuente HTML en `notas/leeme_fuente.html`; PDF con Playwright).
  - `2_INSTRUCCIONES_PARA_EL_PROYECTO.txt` – instrucciones del proyecto (se pegan en claude.ai).
  - `3_SUBIR_AL_PROYECTO/` – conocimiento: `guia-diapositivas-medicina.md` (receta condensada para medicina), logos UCSG,
    `catalogo_estilos_1/2.jpg` (53 estilos con nombre), `ejemplos_buenos_medicina_1/2.jpg` (galería de buenas, sin datos personales).
  - `4_FORMULARIO/formulario.html` – formulario sin internet que genera el texto del pedido (+ `estilos/` con las 53 vistas UCSG).
- Por qué no el artefacto: el formulario «Diapositivas» usa base de datos y aviso al chat ligados a la cuenta de sbx; la amiga no
  tiene esa cuenta. El formulario del kit solo arma el texto para pegar en su chat.
- Para actualizar: cambiar los archivos de `kit/`, regenerar el PDF si cambia la guía y volver a hacer el zip.
