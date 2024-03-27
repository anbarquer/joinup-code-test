
### ¿Cuántas consultas hace cada endpoint a la BD?

* ``/signup/``

A la hora de crear un nuevo usuario, como se ha optado por heredar de la clase ``User`` interna de Django se realizan dos consultas de lectura para comprobar si el usuario ya existe en la base de datos (identificado por el email) y dos de creación para mantener los datos de la tabla ``auth_users`` de Django junto con la de cliente que se ha creado. En resumen: se realizan dos consultas de lectura y dos de escritura.

Una posible forma de cambiar esto es la de crear un modelo propio de usuarios que tenga los mismos atributos que el servicio de autenticación/autorización externo. Con esto no será necesario realizar una comprobación previa ya que como consideramos el email único en caso de intentar crear multiples cuentas con el mismo correo saltará un error en la base de datos.

* ``/profile/``

De la misma forma que en el endpoint anterior, como se ha optado por utilizar la clase ``User`` interna de Django, hay que realizar una subconsulta para tener las dos tablas (``auth_user`` y ``authentication_client``) alineadas. Esto se podría mejorar utilizando un modelo propio para los usuarios de la misma forma que en el apartado anterior.

### ¿Cuántas consultas hace la parte asíncrona?

Las consultas a la base de datos son las mismas que en la versión síncrona. Lo único que cambia es la paralelización del envío de email/SMS en un sistema de tareas a parte que hace que la carga se paralelice entre la API y las tareas en segundo plano.

### ¿Puedes poner un ejemplo de petición (tipo curl) por cada endpoint?

Los ejemplos de pruebas de este tipo están en la sección ``E2E`` del [README](README.md)

## Otras preguntas

* Preguntas relacionadas con la prueba que acabas de realizar:

### ¿Qué te ha parecido la prueba? ¿Te ha gustado? ¿Te ha parecido sencilla, media, compleja?

La prueba en si no es compleja ya que puede hacerse de forma rápida sin mucha complicación.

### ¿Hay algún punto que te haya parecido confuso de la prueba?

La gestión de usuarios. He supuesto que existe un servidor de usuarios externo a la API contra el cual se hace la autenticación/autorización. También he supuesto que esta API va a ser expuesa al exterior por lo que he optado por una validación online mediante tokens. En caso de que fuese una API interna y sólo se podría valorar una validación offline con clave pública/privada.

### ¿Has aprendido algo con esta prueba?

Es la primera vez que creo un servicio en Django con las últimas versiones desde 0 en muchos años. Hasta este momento todo lo que he tocado con Django + DRF ha sido en proyectos ya creados para realizar algún arreglo o exponer nuevos endpoints.

### ¿Cuánto tiempo has tardado en hacer la prueba?

La preparación de todo el boilerplate de Django y hacer que todo funcione unas 4 horas. El resto unas 8 horas repartidas en varios días. Hay que tener en cuenta que he reutilizado trabajo de otras pruebas técnicas, trabajos de la universidad y código personal de mi GitHub.

* En tu vida profesional:

### ¿Qué es lo más divertido que has desarrollado? ¿Qué es lo que más te gusta desarrollar?

Lo más divertido que he desarrollado es un orquestador de ETLs con Python (Airflow) con escalado con Celery a través de pods en Kubernetes. La herramienta tiene muchas opciones de configuración y de escalado por que probé diferentes formas de escalar un sistema de este tipo con esta tecnología.

Lo que más me gusta desarrollar es software que trabaje con grandes cantidades de datos, machine learning, investigación de modelos con notebooks y ver cómo poner estos modelos en producción de la mejor forma posible.

### ¿Qué es lo que más odias desarrollar?

Todo lo que tenga que ver con transacciones bancarias y facturación. No tengo nada en contra de ese caso de uso ni de ese dominio de negocio pero me parece un sistema crítico en el cual cualquier fallo puede ser muy nocivo para la empresa.

### ¿Tienes manías desarrollando? ¿Cuáles son?

Formateo de código siguiendo PEP8 (con algunas excepciones). Tipado como documentación interna y de ayuda para autocompletar.

### ¿Te gustaría comentar algo extra? ¿Te habría gustado que te hiciéramos alguna pregunta?

Aunque nos pasamos de la hora en la primera entrevista pude hacer todas las preguntas que tenía. No tengo ningún comentario más.

### Después de hacer la prueba ¿tienes algunas dudas extras sobre cómo trabajamos?

Después de la prueba y de la entrevista realizada me queda perfectamente clara la forma de trabajar de la empresa.

### ¿Cambiarías algo de la prueba para completarla con algo que consideres importante?

Una posible mejora de esta prueba sería la de preparar un repositorio privado con una base para no tener que crear todo desde 0.
