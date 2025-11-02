# Documento de Conclusiones: Sistema de Asistencia de Alta Seguridad

## Objetivo General

Crear un sistema de asistencia (para eventos Macro y Micro) que elimine la suplantación de identidad ("buddy punching") y sea resistente a los ataques de falsificación (como QR compartidos, GPS falso, teléfonos prestados y ataques técnicos avanzados).

---

## Solución General: Un Sistema de 3 Niveles

Hemos diseñado una solución de tres niveles que cubre a la gran mayoría de estudiantes (Nivel 1), se defiende de hackers (Nivel 2) y gestiona los casos excepcionales (Nivel 3).

---

## Nivel 1: El Flujo de Asistencia (Para el 80% de Alumnos)

El núcleo del sistema es la **Autenticación Multi-Factor (MFA)** que combina la **Identidad** del alumno con su **Ubicación Física**.

### 1. Factor de Identidad (Algo que Eres): Biometría Nativa
* **Mecanismo:** Se utiliza la API `BiometricPrompt` nativa de Android (o el Face ID de iOS).
* **Lógica:** La app **obliga** al usuario a usar su **huella digital o rostro** para confirmar la asistencia.
* **Punto Clave:** Se *prohíbe* explícitamente el "fallback" a PIN o Patrón. Esto es crucial para anular el ataque del "teléfono prestado", ya que un amigo puede saber tu patrón, pero no tiene tu huella.
* **Privacidad:** La universidad **nunca** almacena, ve o gestiona los datos biométricos del alumno. Todo se queda seguro en el teléfono; la app solo recibe un `SÍ` o `NO` del sistema operativo.

### 2. Factor de Ubicación (Dónde Estás):
Aquí es donde el sistema se divide:

* **A) Para Eventos Macro (Auditorios Generales):**
    * **Mecanismo:** **Bluetooth (Virtual Beacon)**.
    * **Lógica:** El ponente principal activa una señal de Bluetooth "blanda" (soft-beacon) desde su app. La app del alumno detecta esta señal y, combinado con la huella (Factor 1), marca la asistencia.
    * **Justificación:** En un auditorio grande, la "fuga de señal" no es un problema crítico, ya que el objetivo es confirmar la presencia en un área amplia.

* **B) Para Eventos Micro (Carpitas / Talleres):**
    * **Mecanismo:** **Doble Factor de Proximidad (`QR Dinámico + Bluetooth RSSI`)**.
    * **Justificación:** Este es el núcleo de la seguridad. Resuelve el problema de la "fuga de señal" (el tipo que se para detrás de la carpa) y el "ataque de retransmisión" (pasar la foto del QR por WhatsApp).
    * **Lógica:**
        1.  **QR Dinámico:** El ponente proyecta un QR que **cambia cada 20-30 segundos**. El alumno debe estar *adentro* (línea de visión) para escanearlo.
        2.  **Bluetooth RSSI (Fuerza de Señal):** Al mismo tiempo, el ponente emite una señal de Bluetooth. La app del alumno debe escanear el QR *Y* medir la fuerza de la señal (RSSI).
        3.  **La "Llave" del Backend:** El servidor solo acepta la asistencia si el `QR es válido` **Y** la `fuerza de la señal (RSSI) es alta` (ej. > -70 dBm), probando que el teléfono está físicamente *adentro* de la carpa y no afuera recibiendo una señal débil.

---

## Nivel 2: Defensas Anti-Fraude Avanzado (Seguridad de la App)

Este nivel protege el sistema contra los "hackers" (el 1% de usuarios técnicos).

* **A) Ataque de Software (Celular "Rooteado"):**
    * **Amenaza:** Un alumno "rootea" su celular para usar un software que **miente** sobre su RSSI o que falsifica la huella digital.
    * **Defensa:** **Google Play Integrity API**. La app, al iniciar, le pregunta a Google si el teléfono está "rooteado" o comprometido. Si lo está, la app se niega a funcionar y bloquea al usuario.

* **B) Ataque de Hardware (Repetidor/Raspberry Pi):**
    * **Amenaza:** Un cómplice esconde un Pi (con un power bank) dentro de la carpa para "retransmitir" la señal de Bluetooth fuerte a un amigo afuera.
    * **Defensa:** **Detección de "Eco" (Doble Señal)**. La app del alumno (afuera) recibirá *dos* señales del ponente: la real (muy débil, `-85 dBm`) y la del repetidor (muy fuerte, `-50 dBm`). La lógica de la app debe detectar esta anomalía ("eco") y rechazar la asistencia.
    * **Defensa Pasiva (La más fuerte):** **Costo/Beneficio**. El riesgo, la complejidad y el costo de ser atrapado plantando hardware (motivo de expulsión) superan infinitamente el beneficio de una asistencia.

---

## Nivel 3: El Plan de Contingencia (Para el 20% de Casos Excepcionales)

Este es el flujo para alumnos sin celular, con batería muerta, sensor roto, etc. El proceso debe ser **seguro** y **"pesado"** (molesto) para desincentivar su uso.

* **Mecanismo:** **Proceso Manual Seguro (MFA Humano/Digital)**.
* **Lógica:**
    1.  **Factor 1 (Verificación Física):** El alumno va con un administrador de asistencia. El alumno da su código.
    2.  El admin busca al alumno en el sistema y ve su **foto oficial de la base de datos de la universidad**.
    3.  El admin **compara visualmente la cara del alumno con la foto** (esto mata al amigo impostor).
    4.  **Factor 2 (Verificación Digital):** Tras la verificación visual, el admin le pide al alumno que re-autentique su identidad.
    5.  El alumno debe **iniciar sesión en la app (o un portal) usando su contraseña maestra de la universidad** (la misma que usa para sus notas o correo institucional).
* **Conclusión:** Este flujo es infalible contra fraudes, ya que un impostor no pasará el filtro visual, y nadie compartiría su contraseña de notas (un riesgo académico mayor).