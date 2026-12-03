# Diccionario de datos

Las variables y unidades describen los archivos sintéticos procesados; no son definiciones validadas de telemetría de un servidor real.

| Conjunto | Variable | Descripción | Tipo en Pandas | Tipo estadístico | Unidad |
| --- | --- | --- | --- | --- | --- |
| sessions_clean.csv | session_id | Identificador único de la sesión simulada. | int64 | nominal | sin unidad |
| sessions_clean.csv | player_id | Clave sintética que relaciona la sesión con un perfil. | int64 | nominal | sin unidad |
| sessions_clean.csv | connect_time | Fecha y hora de conexión registrada por el generador. | str | temporal | fecha y hora |
| sessions_clean.csv | disconnect_time | Fecha y hora de desconexión registrada por el generador. | str | temporal | fecha y hora |
| sessions_clean.csv | duration_min | Duración de la sesión utilizada en el análisis. | float64 | continua | minutos |
| sessions_clean.csv | main_activity | Actividad principal asignada a la sesión. | str | nominal | categoría |
| sessions_clean.csv | zone | Zona del mapa asociada a la sesión. | str | nominal | categoría |
| sessions_clean.csv | pos_x | Coordenada X simulada de la ubicación. | float64 | continua | unidades del mapa |
| sessions_clean.csv | pos_y | Coordenada Y simulada de la ubicación. | float64 | continua | unidades del mapa |
| sessions_clean.csv | pos_z | Coordenada Z simulada de la ubicación. | float64 | continua | unidades del mapa |
| players_clean.csv | player_id | Identificador ficticio de jugador; no corresponde a una identidad real. | int64 | nominal | sin unidad |
| players_clean.csv | job | Trabajo asignado en el escenario simulado. | str | nominal | categoría |
| players_clean.csv | cash | Saldo de efectivo del perfil sintético. | float64 | continua | moneda virtual |
| players_clean.csv | bank | Saldo bancario del perfil sintético. | float64 | continua | moneda virtual |
| players_clean.csv | age_character | Edad del personaje simulado. | float64 | continua | años de personaje |
| players_clean.csv | registered_at | Fecha de registro simulada. | str | temporal | fecha |
| players_clean.csv | last_seen | Fecha de última actividad simulada. | str | temporal | fecha |
| players_clean.csv | banned | Indicador simulado de estado de bloqueo. | bool | binaria | sí/no |
| player_analysis.csv | player_id | Clave ficticia que identifica el perfil en la tabla consolidada. | int64 | nominal | sin unidad |
| player_analysis.csv | job | Trabajo asignado al perfil. | str | nominal | categoría |
| player_analysis.csv | cash | Saldo de efectivo sintético. | float64 | continua | moneda virtual |
| player_analysis.csv | bank | Saldo bancario sintético. | float64 | continua | moneda virtual |
| player_analysis.csv | age_character | Edad del personaje simulado. | float64 | continua | años de personaje |
| player_analysis.csv | registered_at | Fecha de registro simulada. | str | temporal | fecha |
| player_analysis.csv | last_seen | Fecha de última actividad simulada. | str | temporal | fecha |
| player_analysis.csv | banned | Indicador simulado de estado de bloqueo. | bool | binaria | sí/no |
| player_analysis.csv | session_count | Cantidad de sesiones elegibles por jugador. | float64 | discreta | sesiones |
| player_analysis.csv | total_playtime_minutes | Suma de la duración de sesiones elegibles. | float64 | continua | minutos |
| player_analysis.csv | average_session_minutes | Promedio de duración por sesión. | float64 | continua | minutos por sesión |
| player_analysis.csv | active_days | Cantidad de días distintos con sesiones elegibles. | float64 | discreta | días |
| player_analysis.csv | first_session | Fecha y hora de la primera sesión elegible. | str | temporal | fecha y hora |
| player_analysis.csv | last_session | Fecha y hora de la última sesión elegible. | str | temporal | fecha y hora |
| player_analysis.csv | eligible_7d_observation | Indica si hay al menos siete días posibles de observación. | bool | binaria | sí/no |
| player_analysis.csv | returned_after_7d | Indica si el jugador volvió siete días después de su primera sesión. | object | binaria | sí/no |
| player_analysis.csv | repeat_7d_proxy | Proxy sintética de repetición; no equivale a retención real. | bool | binaria | sí/no |
| player_analysis.csv | transaction_count | Cantidad de transacciones elegibles agregadas. | float64 | discreta | transacciones |
| player_analysis.csv | signed_net_transactions | Ingresos menos gastos según el signo sintético de amount. | float64 | continua | moneda virtual |
| player_analysis.csv | gross_income | Suma de importes positivos considerados ingresos por el generador. | float64 | continua | moneda virtual |
| player_analysis.csv | gross_expenses | Suma absoluta de importes negativos considerados gastos. | float64 | continua | moneda virtual |
| player_analysis.csv | average_minutes_per_active_day | Tiempo total dividido por días con actividad. | float64 | continua | minutos por día activo |
