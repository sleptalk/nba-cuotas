# nba-cuotas

Robot que descarga las cuotas NBA de Pinnacle (y dos exchanges) desde The Odds API dos veces al día, a las ~11:07 y ~15:47 hora de Chile.

- Las cuotas se guardan **cifradas** en `cuotas/`. Aunque el repo es público, nadie puede leerlas sin la llave, que está en el repo privado `Modelo_nba`. Así no se redistribuyen los datos de The Odds API.
- La clave de la API está guardada como secreto `ODDS_API_KEY` y nunca aparece en el código ni en los registros.
- Cada corrida cuesta 3 créditos (unos 186 al mes de los 500 del plan gratis).
- Como el repo es público, GitHub Actions no descuenta minutos de tu cuenta.

Para correrlo a mano: pestaña **Actions** → **Cuotas NBA** → **Run workflow**.
