<div style="font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif; max-width: 1200px; margin: 0 auto; padding: 40px 20px; line-height: 1.6; color: #1d1d1f;">

<div align="center" style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 60px 40px; border-radius: 0px; margin-bottom: 50px; box-shadow: 0 4px 20px rgba(0,0,0,0.25); border-bottom: 3px solid #0066cc;">

# <span style="color: #ffffff; font-weight: 700; font-size: 42px; letter-spacing: -1px;">Sistema de Asistencia de Alta Seguridad</span>

### <span style="color: #b8b8b8; font-weight: 400; font-size: 18px; letter-spacing: 1px; text-transform: uppercase;">Documento de Conclusiones</span>

</div>

<div style="background: #f8f9fa; padding: 40px; border-radius: 0px; margin-bottom: 40px; border-left: 4px solid #0066cc;">

## <span style="color: #1a1a2e; font-weight: 600; font-size: 30px;">Objetivo General</span>

<p style="font-size: 17px; color: #2c3e50; line-height: 1.8; margin-top: 20px;">
Crear un sistema de asistencia (para eventos Macro y Micro) que elimine la suplantación de identidad (<em>"buddy punching"</em>) y sea resistente a los ataques de falsificación (como QR compartidos, GPS falso, teléfonos prestados y ataques técnicos avanzados).
</p>

</div>

<div style="background: white; padding: 40px; border-radius: 0px; margin-bottom: 40px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); border: 1px solid #dee2e6;">

## <span style="color: #1a1a2e; font-weight: 600; font-size: 30px;">Solución General: Un Sistema de 3 Niveles</span>

<p style="font-size: 17px; color: #2c3e50; line-height: 1.8; margin-top: 20px;">
Hemos diseñado una solución de tres niveles que cubre a la gran mayoría de estudiantes (Nivel 1), se defiende de hackers (Nivel 2) y gestiona los casos excepcionales (Nivel 3).
</p>

</div>

<div style="background: #2c3e50; padding: 40px; border-radius: 0px; margin-bottom: 40px; box-shadow: 0 2px 8px rgba(0,0,0,0.2); border-top: 3px solid #0066cc;">

## <span style="color: white; font-weight: 700; font-size: 32px; letter-spacing: -0.5px;">NIVEL 1: El Flujo de Asistencia</span>

### <span style="color: #b8b8b8; font-weight: 400; font-size: 16px; text-transform: uppercase; letter-spacing: 1px;">Para el 80% de Alumnos</span>

<p style="font-size: 17px; color: #ecf0f1; line-height: 1.8; margin-top: 25px; font-weight: 400;">
El núcleo del sistema es la <strong>Autenticación Multi-Factor (MFA)</strong> que combina la <strong>Identidad</strong> del alumno con su <strong>Ubicación Física</strong>.
</p>

</div>

<div style="background: white; padding: 40px; border-radius: 0px; margin-bottom: 35px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); border-left: 4px solid #0066cc;">

### <span style="color: #1a1a2e; font-weight: 600; font-size: 26px;">1. Factor de Identidad (Algo que Eres): Biometría Nativa</span>

<table style="width: 100%; border-collapse: collapse; margin-top: 25px; font-size: 15px; border: 1px solid #dee2e6;">
<thead>
<tr style="background: #34495e; color: white;">
<th style="padding: 16px; text-align: left; font-weight: 600; width: 20%;">Aspecto</th>
<th style="padding: 16px; text-align: left; font-weight: 600;">Descripción</th>
</tr>
</thead>
<tbody>
<tr style="background: #f8f9fa;">
<td style="padding: 16px; font-weight: 600; color: #1a1a2e; border-bottom: 1px solid #dee2e6; border-right: 1px solid #dee2e6;">Mecanismo</td>
<td style="padding: 16px; border-bottom: 1px solid #dee2e6; line-height: 1.7; color: #2c3e50;">Se utiliza la API <code style="background: #e9ecef; padding: 3px 8px; border-radius: 3px; color: #495057; border: 1px solid #ced4da;">BiometricPrompt</code> nativa de Android (o el Face ID de iOS)</td>
</tr>
<tr style="background: white;">
<td style="padding: 16px; font-weight: 600; color: #1a1a2e; border-bottom: 1px solid #dee2e6; border-right: 1px solid #dee2e6;">Lógica</td>
<td style="padding: 16px; border-bottom: 1px solid #dee2e6; line-height: 1.7; color: #2c3e50;">La app <strong>obliga</strong> al usuario a usar su <strong>huella digital o rostro</strong> para confirmar la asistencia</td>
</tr>
<tr style="background: #f8f9fa;">
<td style="padding: 16px; font-weight: 600; color: #1a1a2e; border-bottom: 1px solid #dee2e6; border-right: 1px solid #dee2e6;">Punto Clave</td>
<td style="padding: 16px; border-bottom: 1px solid #dee2e6; line-height: 1.7; color: #2c3e50;">Se <em>prohíbe</em> explícitamente el "fallback" a PIN o Patrón. Esto es crucial para anular el ataque del "teléfono prestado", ya que un amigo puede saber tu patrón, pero no tiene tu huella</td>
</tr>
<tr style="background: white;">
<td style="padding: 16px; font-weight: 600; color: #1a1a2e; border-right: 1px solid #dee2e6;">Privacidad</td>
<td style="padding: 16px; line-height: 1.7; color: #2c3e50;">La universidad <strong>nunca</strong> almacena, ve o gestiona los datos biométricos del alumno. Todo se queda seguro en el teléfono; la app solo recibe un <code style="background: #d4edda; padding: 3px 8px; border-radius: 3px; color: #155724; border: 1px solid #c3e6cb;">SÍ</code> o <code style="background: #f8d7da; padding: 3px 8px; border-radius: 3px; color: #721c24; border: 1px solid #f5c6cb;">NO</code> del sistema operativo</td>
</tr>
</tbody>
</table>

</div>

<div style="background: white; padding: 40px; border-radius: 0px; margin-bottom: 35px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); border-left: 4px solid #0066cc;">

### <span style="color: #1a1a2e; font-weight: 600; font-size: 26px;">2. Factor de Ubicación (Dónde Estás)</span>

<p style="font-size: 16px; color: #6c757d; line-height: 1.8; margin-top: 20px; font-style: italic;">
Aquí es donde el sistema se divide:
</p>

<div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); padding: 30px; border-radius: 16px; margin: 25px 0; border: 2px solid rgba(255,255,255,0.5);">

#### <span style="color: #374151; font-weight: 600; font-size: 22px;">📍 A) Para Eventos Macro (Auditorios Generales)</span>

<table style="width: 100%; border-collapse: collapse; margin-top: 20px; font-size: 15px; background: white; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
<thead>
<tr style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);">
<th style="padding: 15px; text-align: left; font-weight: 600; color: #374151; width: 30%;">Componente</th>
<th style="padding: 15px; text-align: left; font-weight: 600; color: #374151;">Detalle</th>
</tr>
</thead>
<tbody>
<tr>
<td style="padding: 15px; font-weight: 600; color: #4facfe; border-bottom: 1px solid #f3f4f6;">Mecanismo</td>
<td style="padding: 15px; border-bottom: 1px solid #f3f4f6; line-height: 1.7;"><strong>Bluetooth (Virtual Beacon)</strong></td>
</tr>
<tr>
<td style="padding: 15px; font-weight: 600; color: #4facfe; border-bottom: 1px solid #f3f4f6;">Lógica</td>
<td style="padding: 15px; border-bottom: 1px solid #f3f4f6; line-height: 1.7;">El ponente principal activa una señal de Bluetooth "blanda" (soft-beacon) desde su app. La app del alumno detecta esta señal y, combinado con la huella (Factor 1), marca la asistencia</td>
</tr>
<tr>
<td style="padding: 15px; font-weight: 600; color: #4facfe;">Justificación</td>
<td style="padding: 15px; line-height: 1.7;">En un auditorio grande, la "fuga de señal" no es un problema crítico, ya que el objetivo es confirmar la presencia en un área amplia</td>
</tr>
</tbody>
</table>

</div>

<div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); padding: 30px; border-radius: 16px; margin: 25px 0; border: 2px solid rgba(255,255,255,0.5);">

#### <span style="color: #374151; font-weight: 600; font-size: 22px;">📍 B) Para Eventos Micro (Carpitas / Talleres)</span>

<table style="width: 100%; border-collapse: collapse; margin-top: 20px; font-size: 15px; background: white; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
<thead>
<tr style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);">
<th style="padding: 15px; text-align: left; font-weight: 600; color: #374151; width: 30%;">Componente</th>
<th style="padding: 15px; text-align: left; font-weight: 600; color: #374151;">Detalle</th>
</tr>
</thead>
<tbody>
<tr>
<td style="padding: 15px; font-weight: 600; color: #f97316; border-bottom: 1px solid #f3f4f6;">Mecanismo</td>
<td style="padding: 15px; border-bottom: 1px solid #f3f4f6; line-height: 1.7;"><strong>Doble Factor de Proximidad</strong> (<code style="background: #fef3c7; padding: 2px 6px; border-radius: 4px; color: #92400e;">QR Dinámico + Bluetooth RSSI</code>)</td>
</tr>
<tr>
<td style="padding: 15px; font-weight: 600; color: #f97316;">Justificación</td>
<td style="padding: 15px; line-height: 1.7;">Este es el núcleo de la seguridad. Resuelve el problema de la "fuga de señal" (el tipo que se para detrás de la carpa) y el "ataque de retransmisión" (pasar la foto del QR por WhatsApp)</td>
</tr>
</tbody>
</table>

<div style="background: white; padding: 25px; border-radius: 12px; margin-top: 25px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">

<p style="font-weight: 600; font-size: 18px; color: #f97316; margin-bottom: 20px;">Lógica del Proceso:</p>

<div style="background: #fef3c7; padding: 15px 20px; border-radius: 8px; margin-bottom: 15px; border-left: 4px solid #f59e0b;">
<strong style="color: #92400e;">1. QR Dinámico:</strong> El ponente proyecta un QR que <strong>cambia cada 20-30 segundos</strong>. El alumno debe estar <em>adentro</em> (línea de visión) para escanearlo.
</div>

<div style="background: #dbeafe; padding: 15px 20px; border-radius: 8px; margin-bottom: 15px; border-left: 4px solid #3b82f6;">
<strong style="color: #1e40af;">2. Bluetooth RSSI (Fuerza de Señal):</strong> Al mismo tiempo, el ponente emite una señal de Bluetooth. La app del alumno debe escanear el QR <em>Y</em> medir la fuerza de la señal (RSSI).
</div>

<div style="background: #d1fae5; padding: 15px 20px; border-radius: 8px; border-left: 4px solid #10b981;">
<strong style="color: #065f46;">3. La "Llave" del Backend:</strong> El servidor solo acepta la asistencia si el <code style="background: #fef3c7; padding: 2px 6px; border-radius: 4px; color: #92400e;">QR es válido</code> <strong>Y</strong> la <code style="background: #dbeafe; padding: 2px 6px; border-radius: 4px; color: #1e40af;">fuerza de la señal (RSSI) es alta</code> (ej. > -70 dBm), probando que el teléfono está físicamente <em>adentro</em> de la carpa y no afuera recibiendo una señal débil.
</div>

</div>

</div>

</div>

<div style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); padding: 50px 40px; border-radius: 24px; margin: 50px 0 40px 0; box-shadow: 0 15px 50px rgba(250, 112, 154, 0.3);">

## <span style="color: white; font-weight: 700; font-size: 36px; letter-spacing: -0.5px;">🛡️ NIVEL 2: Defensas Anti-Fraude Avanzado</span>

### <span style="color: rgba(255,255,255,0.95); font-weight: 400; font-size: 20px; font-style: italic;">Seguridad de la App</span>

<p style="font-size: 18px; color: white; line-height: 1.8; margin-top: 25px; font-weight: 400;">
Este nivel protege el sistema contra los "hackers" (el 1% de usuarios técnicos).
</p>

</div>

<div style="background: white; padding: 40px; border-radius: 20px; margin-bottom: 35px; box-shadow: 0 8px 30px rgba(0,0,0,0.08); border-left: 5px solid #fa709a;">

### <span style="color: #fa709a; font-weight: 600; font-size: 28px;">💻 A) Ataque de Software (Celular "Rooteado")</span>

<table style="width: 100%; border-collapse: collapse; margin-top: 25px; font-size: 16px;">
<thead>
<tr style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); color: white;">
<th style="padding: 18px; text-align: left; border-radius: 8px 0 0 0; font-weight: 600; width: 25%;">Tipo</th>
<th style="padding: 18px; text-align: left; border-radius: 0 8px 0 0; font-weight: 600;">Descripción</th>
</tr>
</thead>
<tbody>
<tr style="background: #fef3f2;">
<td style="padding: 18px; font-weight: 600; color: #dc2626; border-bottom: 1px solid #e5e7eb;">Amenaza</td>
<td style="padding: 18px; border-bottom: 1px solid #e5e7eb; line-height: 1.7;">Un alumno "rootea" su celular para usar un software que <strong>miente</strong> sobre su RSSI o que falsifica la huella digital</td>
</tr>
<tr style="background: #f0fdf4;">
<td style="padding: 18px; font-weight: 600; color: #16a34a;">Defensa</td>
<td style="padding: 18px; line-height: 1.7;"><strong>Google Play Integrity API</strong> - La app, al iniciar, le pregunta a Google si el teléfono está "rooteado" o comprometido. Si lo está, la app se niega a funcionar y bloquea al usuario</td>
</tr>
</tbody>
</table>

</div>

<div style="background: white; padding: 40px; border-radius: 20px; margin-bottom: 35px; box-shadow: 0 8px 30px rgba(0,0,0,0.08); border-left: 5px solid #fa709a;">

### <span style="color: #fa709a; font-weight: 600; font-size: 28px;">⚙️ B) Ataque de Hardware (Repetidor/Raspberry Pi)</span>

<table style="width: 100%; border-collapse: collapse; margin-top: 25px; font-size: 16px;">
<thead>
<tr style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); color: white;">
<th style="padding: 18px; text-align: left; border-radius: 8px 0 0 0; font-weight: 600; width: 25%;">Tipo</th>
<th style="padding: 18px; text-align: left; border-radius: 0 8px 0 0; font-weight: 600;">Descripción</th>
</tr>
</thead>
<tbody>
<tr style="background: #fef3f2;">
<td style="padding: 18px; font-weight: 600; color: #dc2626; border-bottom: 1px solid #e5e7eb;">Amenaza</td>
<td style="padding: 18px; border-bottom: 1px solid #e5e7eb; line-height: 1.7;">Un cómplice esconde un Pi (con un power bank) dentro de la carpa para "retransmitir" la señal de Bluetooth fuerte a un amigo afuera</td>
</tr>
<tr style="background: #eff6ff;">
<td style="padding: 18px; font-weight: 600; color: #2563eb; border-bottom: 1px solid #e5e7eb;">Defensa Activa</td>
<td style="padding: 18px; border-bottom: 1px solid #e5e7eb; line-height: 1.7;"><strong>Detección de "Eco" (Doble Señal)</strong> - La app del alumno (afuera) recibirá <em>dos</em> señales del ponente: la real (muy débil, <code style="background: #fee2e2; padding: 2px 6px; border-radius: 4px; color: #991b1b;">-85 dBm</code>) y la del repetidor (muy fuerte, <code style="background: #d1fae5; padding: 2px 6px; border-radius: 4px; color: #065f46;">-50 dBm</code>). La lógica de la app debe detectar esta anomalía ("eco") y rechazar la asistencia</td>
</tr>
<tr style="background: #f0fdf4;">
<td style="padding: 18px; font-weight: 600; color: #16a34a;">Defensa Pasiva</td>
<td style="padding: 18px; line-height: 1.7;"><strong>Costo/Beneficio</strong> - El riesgo, la complejidad y el costo de ser atrapado plantando hardware (motivo de expulsión) superan infinitamente el beneficio de una asistencia</td>
</tr>
</tbody>
</table>

</div>

<div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 50px 40px; border-radius: 24px; margin: 50px 0 40px 0; box-shadow: 0 15px 50px rgba(240, 147, 251, 0.3);">

## <span style="color: white; font-weight: 700; font-size: 36px; letter-spacing: -0.5px;">🆘 NIVEL 3: El Plan de Contingencia</span>

### <span style="color: rgba(255,255,255,0.95); font-weight: 400; font-size: 20px; font-style: italic;">Para el 20% de Casos Excepcionales</span>

<p style="font-size: 18px; color: white; line-height: 1.8; margin-top: 25px; font-weight: 400;">
Este es el flujo para alumnos sin celular, con batería muerta, sensor roto, etc. El proceso debe ser <strong>seguro</strong> y <strong>"pesado"</strong> (molesto) para desincentivar su uso.
</p>

</div>

<div style="background: white; padding: 40px; border-radius: 20px; margin-bottom: 35px; box-shadow: 0 8px 30px rgba(0,0,0,0.08); border-left: 5px solid #f093fb;">

### <span style="color: #f093fb; font-weight: 600; font-size: 28px;">🔐 Proceso Manual Seguro (MFA Humano/Digital)</span>

<p style="font-weight: 600; font-size: 19px; color: #1d1d1f; margin: 25px 0 20px 0;">Pasos del Proceso:</p>

<div style="display: flex; flex-direction: column; gap: 20px;">

<div style="background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%); padding: 20px 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
<span style="display: inline-block; background: white; color: #667eea; font-weight: 700; font-size: 20px; width: 36px; height: 36px; border-radius: 50%; text-align: center; line-height: 36px; margin-right: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">1</span>
<strong style="color: #374151; font-size: 17px;">Factor 1 (Verificación Física):</strong>
<p style="margin: 10px 0 0 48px; color: #1f2937; line-height: 1.7;">El alumno va con un administrador de asistencia. El alumno da su código.</p>
</div>

<div style="background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 100%); padding: 20px 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
<span style="display: inline-block; background: white; color: #667eea; font-weight: 700; font-size: 20px; width: 36px; height: 36px; border-radius: 50%; text-align: center; line-height: 36px; margin-right: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">2</span>
<p style="margin: 0 0 0 48px; color: #1f2937; line-height: 1.7;">El admin busca al alumno en el sistema y ve su <strong>foto oficial de la base de datos de la universidad</strong>.</p>
</div>

<div style="background: linear-gradient(135deg, #fdcbf1 0%, #e6dee9 100%); padding: 20px 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
<span style="display: inline-block; background: white; color: #667eea; font-weight: 700; font-size: 20px; width: 36px; height: 36px; border-radius: 50%; text-align: center; line-height: 36px; margin-right: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">3</span>
<p style="margin: 0 0 0 48px; color: #1f2937; line-height: 1.7;">El admin <strong>compara visualmente la cara del alumno con la foto</strong> (esto mata al amigo impostor).</p>
</div>

<div style="background: linear-gradient(135deg, #a1c4fd 0%, #c2e9fb 100%); padding: 20px 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
<span style="display: inline-block; background: white; color: #667eea; font-weight: 700; font-size: 20px; width: 36px; height: 36px; border-radius: 50%; text-align: center; line-height: 36px; margin-right: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">4</span>
<strong style="color: #374151; font-size: 17px;">Factor 2 (Verificación Digital):</strong>
<p style="margin: 10px 0 0 48px; color: #1f2937; line-height: 1.7;">Tras la verificación visual, el admin le pide al alumno que re-autentique su identidad.</p>
</div>

<div style="background: linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%); padding: 20px 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
<span style="display: inline-block; background: white; color: #667eea; font-weight: 700; font-size: 20px; width: 36px; height: 36px; border-radius: 50%; text-align: center; line-height: 36px; margin-right: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">5</span>
<p style="margin: 0 0 0 48px; color: #1f2937; line-height: 1.7;">El alumno debe <strong>iniciar sesión en la app (o un portal) usando su contraseña maestra de la universidad</strong> (la misma que usa para sus notas o correo institucional).</p>
</div>

</div>

<div style="background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); padding: 25px 30px; border-radius: 16px; margin-top: 30px; border-left: 5px solid #4caf50; box-shadow: 0 4px 20px rgba(76, 175, 80, 0.15);">
<p style="margin: 0; font-size: 17px; line-height: 1.8; color: #1b5e20;">
<strong style="color: #2e7d32; font-size: 18px;">✅ Conclusión:</strong> Este flujo es infalible contra fraudes, ya que un impostor no pasará el filtro visual, y nadie compartiría su contraseña de notas (un riesgo académico mayor).
</p>
</div>

</div>

<div align="center" style="margin-top: 60px; padding: 30px; background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); border-radius: 16px;">
<p style="font-size: 14px; color: #6b7280; margin: 0; font-style: italic;">Documento diseñado con tipografía Apple System</p>
</div>

</div>