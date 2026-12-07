# RESTful API

## 0. Basics of HTTP/HTTPS

**HTTP vs HTTPS**

- HTTP envía los datos sin cifrar; cualquiera que intercepte la conexión puede leer o modificarlos.
- HTTPS es HTTP sobre SSL/TLS: cifra los datos, autentica el servidor mediante certificado y garantiza la integridad del mensaje.
- HTTP usa el puerto 80 y HTTPS el 443.

**Estructura de una petición**

    GET /index.html HTTP/1.1
    Host: www.example.com
    User-Agent: Mozilla/5.0
    Accept: text/html

**Estructura de una respuesta**

    HTTP/1.1 200 OK
    Content-Type: text/html
    Content-Length: 1024

    <html>...</html>

**Métodos HTTP**

| Método | Descripción | Caso de uso |
|---|---|---|
| GET | Obtiene un recurso sin modificarlo | Cargar una página o consultar una API |
| POST | Envía datos para crear un recurso | Enviar un formulario o crear un usuario |
| PUT | Reemplaza un recurso completo | Actualizar un perfil entero |
| DELETE | Elimina un recurso | Borrar un registro |

**Códigos de estado**

| Código | Significado | Escenario |
|---|---|---|
| 200 | OK | La página o los datos se entregaron correctamente |
| 301 | Moved Permanently | Una URL antigua redirige a la nueva de forma permanente |
| 400 | Bad Request | El cliente envió un JSON mal formado |
| 404 | Not Found | Se pidió un recurso que no existe en el servidor |
| 500 | Internal Server Error | El servidor falló al procesar la petición |

## 1. Consume data from an API using command line tools (curl)

Herramientas usadas: `curl` y `jq` (para dar formato al JSON).

    curl --version
    curl http://example.com
    curl https://jsonplaceholder.typicode.com/posts
    curl -I https://jsonplaceholder.typicode.com/posts
    curl -X POST -d "title=foo&body=bar&userId=1" https://jsonplaceholder.typicode.com/posts
    curl -s https://jsonplaceholder.typicode.com/posts | jq '.[0]'

- `curl` sin opciones hace una petición GET y muestra el cuerpo de la respuesta.
- `-I` muestra solo las cabeceras, sin el cuerpo.
- `-X POST -d` envía datos con el método POST. JSONPlaceholder simula la creación y responde con `id` 101.
- `-s` oculta la barra de progreso, y `jq '.[0]'` muestra el primer elemento del arreglo JSON con formato.