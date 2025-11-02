# Diseño y Simulación del Proyecto del Grupo 3 (Red para una Ciudad Inteligente) en Cisco Packet Tracer

## 1. **Planificación y Cálculo de Subredes (VLSM)**

Antes de empezar en Packet Tracer, debes realizar los cálculos de VLSM. El objetivo es dividir la red base 172.16.0.0 en subredes eficientes para cada zona y las WAN.

**Pasos:**

1.  **Listar los requisitos de hosts de mayor a menor:**
    *   Zona de tráfico: 600 hosts
    *   Zona de salud: 250 hosts
    *   Zona administrativa: 100 hosts
    *   Zona de emergencias: 50 hosts
    *   Zona de sensores ambientales: 25 hosts
    *   3 redes WAN: 12 hosts (considera que cada WAN podría necesitar 2 direcciones IP para los interfaces de router, por lo que necesitarías subredes que soporten al menos 2 hosts por cada WAN, es decir, 3 subredes de 2 hosts cada una).

2.  **Calcular la máscara de subred y el número de hosts disponibles para cada una:**
    *   Para 600 hosts: Necesitas al menos 2^10 = 1024 hosts disponibles. Esto requiere una máscara de /22.
    *   Para 250 hosts: Necesitas al menos 2^8 = 256 hosts disponibles. Esto requiere una máscara de /24.
    *   Para 100 hosts: Necesitas al menos 2^7 = 128 hosts disponibles. Esto requiere una máscara de /25.
    *   Para 50 hosts: Necesitas al menos 2^6 = 64 hosts disponibles. Esto requiere una máscara de /26.
    *   Para 25 hosts: Necesitas al menos 2^5 = 32 hosts disponibles. Esto requiere una máscara de /27.
    *   Para 3 redes WAN (cada una con al menos 2 hosts): Necesitas al menos 2^2 = 4 hosts disponibles. Esto requiere una máscara de /30 para cada WAN.

3.  **Asignar las subredes de forma secuencial desde la red base 172.16.0.0:**
    *   Empieza con la subred más grande (Zona de tráfico), luego la siguiente más grande, y así sucesivamente.
    *   Calcula la dirección de red, el rango de IPs utilizables y la dirección de broadcast para cada subred.

    **Ejemplo (Parcial, necesitarás completar):**

    | Zona/Red WAN             | Hosts Requeridos | Máscara de Subred | Dirección de Red | Rango IP Utilizable         | Broadcast          |
    | :----------------------- | :--------------- | :---------------- | :--------------- | :-------------------------- | :----------------- |
    | Zona de Tráfico          | 600              | /22 (255.255.252.0) | 172.16.0.0       | 172.16.0.1 - 172.16.3.254   | 172.16.3.255       |
    | Zona de Salud            | 250              | /24 (255.255.255.0) | 172.16.4.0       | 172.16.4.1 - 172.16.4.254   | 172.16.4.255       |
    | ... (continuar con el resto) |                  |                   |                  |                             |                    |
    | WAN 1                    | 2 (para enlaces) | /30 (255.255.255.252) | ...              | ...                         | ...                |
    | WAN 2                    | 2 (para enlaces) | /30 (255.255.255.252) | ...              | ...                         | ...                |
    | WAN 3                    | 2 (para enlaces) | /30 (255.255.255.252) | ...              | ...                         | ...                |

    *Esta tabla es la que generarías como parte de tus requisitos y luego usarías para configurar en Packet Tracer.*

## 2. **Diseño en Cisco Packet Tracer**

### **Elementos a Utilizar:**

*   **Routers:** Necesitarás al menos un router central que conecte todas las subredes internas (zonas de la ciudad) y posiblemente otros routers para simular la conexión a las redes WAN externas.
    *   Para el router central, asegúrate de que tenga suficientes interfaces GigabitEthernet para conectar todas las VLAN/subredes internas y puertos seriales para las WAN. Es posible que necesites agregar módulos WIC-2T o HWIC-2T para puertos seriales.
*   **Switches:** Para cada zona, utiliza un switch Layer 2 (por ejemplo, 2960) para conectar los hosts.
*   **End Devices (Dispositivos Finales):**
    *   **PCs/Laptops:** Para representar hosts en cada zona. Para las zonas con muchos hosts (Tráfico, Salud), no necesitas poner 600 PCs; con unos pocos (2-3) por subred es suficiente para la demostración y las pruebas.
    *   **Servidores:** Si quieres simular algún servicio en una zona específica (por ejemplo, un servidor de monitoreo en la zona de tráfico).
    *   **IoT Devices (Dispositivos IoT):** Para la zona de sensores ambientales, puedes usar los dispositivos IoT que ofrece Packet Tracer (sensores, actuadores).

### **Pasos en Packet Tracer:**

1.  **Configurar los Routers:**
    *   Arrastra los routers necesarios al espacio de trabajo.
    *   **Conectar Interfaces:**
        *   Conecta las interfaces GigabitEthernet del router central a los switches de cada zona.
        *   Conecta los puertos seriales del router central a otros routers (que representarán las WAN) usando cables seriales DCE/DTE.
    *   **Configurar Interfaces:**
        *   Para cada interfaz conectada a una subred interna, asigna la dirección IP de la puerta de enlace (normalmente la primera IP utilizable de la subred) y la máscara de subred correspondiente.
        *   Para las interfaces seriales de las WAN, asigna las IPs de los enlaces WAN y las máscaras /30.
        *   ¡Asegúrate de encender las interfaces (`no shutdown`)!
    *   **Configurar Enrutamiento:**
        *   Utiliza un protocolo de enrutamiento dinámico (por ejemplo, OSPF o EIGRP) para que los routers aprendan las rutas entre las diferentes subredes y las redes WAN. Esto es crucial para la comunicación entre zonas y hacia el "exterior".
        *   Alternativamente, puedes usar rutas estáticas si la red es muy simple, pero para una "ciudad inteligente" se prefiere dinámico.

2.  **Configurar los Switches:**
    *   Arrastra un switch por cada zona.
    *   Conecta los PCs/dispositivos IoT a los puertos del switch.
    *   Conecta un puerto del switch a la interfaz GigabitEthernet del router central.
    *   **Opcional pero recomendado para eficiencia:** Si el router central tiene pocas interfaces físicas y tienes muchas subredes, puedes usar VLANs en los switches y "Router on a Stick" en el router central. Esto implica crear una interfaz sub-virtual (sub-interface) por cada VLAN en el router.

3.  **Configurar los Dispositivos Finales (PCs, Laptops, IoT Devices):**
    *   **Dirección IP:** Asigna una dirección IP estática dentro del rango utilizable de su subred.
    *   **Máscara de Subred:** La máscara de subred correspondiente.
    *   **Gateway Predeterminado (Default Gateway):** La dirección IP de la interfaz del router a la que está conectada su subred.
    *   **DNS Server (Opcional):** Si quieres simular un servidor DNS, configúralo.

4.  **Conexión de las Redes WAN:**
    *   Conecta routers adicionales para simular las redes WAN externas. Estos routers también necesitarán IPs en sus interfaces conectadas al router central de la ciudad.
    *   Configura el enrutamiento (OSPF/EIGRP) entre el router central y los routers WAN para permitir la comunicación.

## 3. **Verificación y Pruebas**

Una vez que todo esté configurado:

*   **Pings:** Envía pings entre PCs de la misma subred, entre PCs de diferentes subredes (a través del router) y entre PCs de la ciudad y dispositivos en las redes WAN.
*   **Traceroute:** Usa la herramienta `traceroute` para verificar el camino que toman los paquetes.
*   **Modo de Simulación:** Utiliza el modo de simulación de Packet Tracer para observar el flujo de los paquetes y depurar posibles problemas de configuración.
*   **Verificar Tablas de Enrutamiento:** En los routers, usa `show ip route` para asegurarte de que todas las subredes estén correctamente anunciadas y aprendidas.
*   **Verificar Configuración de Interfaces:** Usa `show ip interface brief` en los routers para confirmar que las IPs y estados de las interfaces son correctos.

## 4. **Informe (para subir al Blearnin)**

Tu informe debe incluir:

*   **Introducción:** Breve descripción del proyecto.
*   **Contexto:** Los requisitos de la "Ciudad Inteligente".
*   **Cálculo de VLSM:** La tabla completa de direccionamiento (red, broadcast, máscara, rango utilizable) para todas las zonas y WANs.
*   **Diagrama de Red:** Una captura de pantalla clara del diseño en Packet Tracer.
*   **Configuraciones de los Dispositivos:**
    *   Configuraciones relevantes de los routers (interfaces, enrutamiento).
    *   Configuraciones de los switches (si se usaron VLANs).
    *   Ejemplos de configuración de IP de los End Devices.
*   **Pruebas y Verificación:** Capturas de pantalla de pings exitosos y `show ip route`.
*   **Conclusiones:** Un resumen de los aprendizajes y desafíos.

Este mapeo te da una estructura clara para trabajar en tu proyecto en Cisco Packet Tracer. ¡Mucha suerte!