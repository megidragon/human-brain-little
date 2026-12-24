# Entrenar en el simulador de física

El cerebro aprende aquí a mover un cuerpo con peso, músculos y manos que agarran de verdad. Todo pasa en el [simulador de física](https://github.com/megidragon/trainig-physics-simulator), con su módulo `cuerpo-humano`. El entrenamiento en el mundo de Minecraft sigue descrito en [ENTRENAMIENTO.md](ENTRENAMIENTO.md).

- [Prepararlo](#prepararlo)
- [Ver una lección](#ver-una-lección)
- [Entrenar a un alumno](#entrenar-a-un-alumno)
- [Cómo se sabe si aprendió](#cómo-se-sabe-si-aprendió)
- [Las lecciones](#las-lecciones)
- [La escalera de objetivos](#la-escalera-de-objetivos)
- [**Cómo definir un objetivo nuevo**](#cómo-definir-un-objetivo-nuevo)
- [Qué no puede hacer este cuerpo](#qué-no-puede-hacer-este-cuerpo)
- [Los archivos](#los-archivos)

## Prepararlo

1. El simulador va en `../personal/trainig-physics-simulator`, al lado de este proyecto. Si está en otro sitio, se dice con la variable de entorno `SIMULADOR`.
2. Se compila una vez, dentro de su carpeta:

   ```bash
   cargo build --release
   ```

3. Se comprueba que todo funciona, sin cerebro. Lo ya medido no se repite, salvo con `--otra-vez`, que hace falta cuando cambia el simulador y tarda un cuarto de hora:

   ```bash
   python -m entrenamiento.fisica comprobar
   ```

## Ver una lección

```bash
python -m entrenamiento.fisica mostrar comer
```

La orden dice qué experimento hay que iniciar en el panel del simulador, y repite la lección hasta que se pulsa Ctrl+C. Con `--quien` se elige quién mueve el cuerpo:

| `--quien` | Quién |
|---|---|
| `maestro` | El maestro lleva el cuerpo de la mano. Es una demostración |
| `experto` | Un programa que ya sabe, con los mismos músculos que el cerebro |
| `nadie` | Un cuerpo inerte |
| el nombre de un alumno | Ese cerebro, solo y sin aprender |

## Entrenar a un alumno

```bash
python -m entrenamiento.fisica entrenar ana_fisica --receta sostenerse --minutos 60 --dispositivo gpu
```

Si no existe, nace con esa receta. Si ya existe, sigue donde estaba, y la receta no hace falta repetirla: la lleva apuntada. Va por etapas:

1. **Practica** unos minutos el objetivo que le toca (`--etapa`, 10). Uno de cada cinco es de repaso de lo que ya superó.
2. **Se examina** solo, sin aprender y sin premio: del objetivo, y de dos de los superados.
3. **Si aprueba**, se examina otra vez en situaciones que no ha visto nunca. Si vuelve a aprobar, el objetivo está superado y pasa al siguiente.

Mientras practica va solo. El maestro le ayuda cuando una articulación lleva 0,3 segundos lejos de donde debería (más de un octavo de su recorrido): la coge, la lleva y la suelta al medio segundo. Cada lección puede decir de otra manera qué es ir mal: en la de sostener algo, que la mano afloje. Llevarlo siempre de la mano no le enseña, porque aprende a querer quedarse donde ya está ([ayuda.py](../entrenamiento/ayuda.py)). Con `--ayuda 0.5` el maestro pone siempre la mitad.

**Lo que ya sabe sostener no se lo sujeta nadie.** Cuando supera `cabeza`, el maestro deja de sujetarle la cabeza en las demás lecciones, y cuando supera `tronco`, le quita la correa. Si se los siguieran sujetando, se le olvidarían en pocos minutos ([estudio, 27.5](ESTUDIO_APRENDIZAJE.md#27-sostenerse-el-circuito-y-la-regla-que-lo-aprenden-24-de-diciembre-de-2026)). En los exámenes sí se le sujeta lo que diga el objetivo.

| Orden | Para qué |
|---|---|
| `examinar ALUMNO [OBJETIVO…]` | Solo examinarlo |
| `descansar ALUMNO --minutos 20` | Noches y días sin maestro, y luego el examen de todo lo superado. Dice si lo aprendido se conserva |
| `informe ALUMNO` | Rehacer el informe |
| `escalera ALUMNO` | Por dónde va |

### Con qué cerebro nace

Una **receta** dice de qué cerebro nace un alumno y con qué regla aprende. Son archivos de [recetas/](../entrenamiento/fisica/recetas/):

| Receta | Para qué |
|---|---|
| [sostenerse](../entrenamiento/fisica/recetas/sostenerse.toml) | La que ha aprendido a sostener la cabeza, a sentarse erguido y a tenerse de pie en un andador sujeto. Tiene los reflejos de un recién nacido: estiramiento, prensión y pasos |

La primera vez cría al recién nacido, en un minuto o dos, y lo guarda en `resultados/recien_nacidos/`. Otra `--semilla` es otro recién nacido. Sin `--receta` nace el cerebro de fábrica, el mismo que vive en Minecraft: no tiene esos reflejos ni esa regla, y no se ha probado en estas lecciones.

### Opciones para ensayos

Apagadas si no se piden:

- `--lecciones cabeza,tronco,de_pie`: solo le tocan los objetivos de esas lecciones. Sirve para practicar una rama mientras otra está atascada.
- `--correa-callada`: el alumno no nota la correa ni nada de lo que lo sujeta en lo que esa lección no enseña. Se decide al crearlo y va con él. La receta `sostenerse` ya la pide.
- `--sujetar-siempre`: le sujeta también lo que ya sabe sostener, para comparar.

Para parar sin perder nada, se crea un archivo vacío llamado `PARAR` en la carpeta del alumno: termina la etapa y lo guarda todo.

**Se puede ver en vivo, si se pide.** El entrenamiento usa el simulador sin ventana y no enseña nada. Con `--en-vivo`, el panel puede mirarlo mientras dura, sin cambiar lo que pasa. Se abre desde la carpeta del simulador, con el nombre del alumno:

```bash
cargo run --release --bin simulador -- --en-vivo ana_fisica
```

La pestaña sigue al alumno de una lección a la siguiente y también en los exámenes. Entre una y otra se queda quieta unos segundos, mientras carga la escena. Si el panel ya está abierto, el alumno aparece solo arriba a la izquierda, en **En marcha**.

**Queda registrado todo el aprendizaje** en `entrenamiento/alumnos/NOMBRE/`:

| Archivo | Qué guarda |
|---|---|
| `informe.md`, `informe.png` | El resumen: por dónde va, sus notas, la ayuda que necesita y cómo cambian sus pesos |
| `fisica.json` | Cada etapa: qué practicó, sus exámenes, cuánto dispara cada parte del cerebro |
| `pesos.jsonl`, `pesos.npz` | Cómo han cambiado sus sinapsis, etapa a etapa ([registro.py](../cerebro/registro.py)) |
| `practica.csv` | Cada minuto de práctica |
| `cerebro/` | El cerebro, que se puede cargar en cualquier mundo |

## Cómo se sabe si aprendió

Una nota sola engaña. Cada examen tiene al lado con qué compararla, y para superar un objetivo hay que cumplir las tres cosas:

| Se compara con | Para superarlo |
|---|---|
| La nota de aprobado | La media llega, y ninguna de las veces se queda a más de 0,15 |
| Un cuerpo que no hace nada | Le saca al menos 0,15 |
| Sus mismos movimientos, repetidos **de memoria** con las cosas en otro sitio | Le saca al menos 0,15. Solo en los objetivos en los que hay que mirar |

El examen mismo también se examina antes de usarlo, con `comprobar`: tiene que aprobarlo un experto con los mismos músculos, y suspenderlo un cuerpo inerte. Si no, no dice nada del cerebro.

**Para afirmar que aprendió hace falta además un control:** otro alumno que nace del mismo cerebro y hace exactamente lo mismo, episodio a episodio, pero con el aprendizaje de los movimientos parado. Si mejora igual, no era aprendizaje. Si se corta, o si el otro ha seguido practicando, la misma orden lo retoma donde estaba.

```bash
python -m entrenamiento.fisica entrenar ana_control --como ana_fisica --control --dispositivo gpu
```

### Trampas en las que ya caímos

Son falsos aciertos que salieron al medir, y por eso cada uno tiene ahora su freno. Conviene repasarlos al inventar un examen:

| Parecía que… | Y era que… | Ahora |
|---|---|---|
| La mano se acerca a lo que le ofrecen | Un brazo inerte se descuelga y se acerca igual | Cuenta tocarlo, no acercarse |
| Camina | Se caía hacia delante | Un paso es adelantar un pie y luego el otro, sin caerse entre medias |
| Llega a la meta | Se caía, lo levantaban más adelante, y otra vez | Quien lo levanta lo devuelve a donde estaba |
| Agarra cuando le dan algo | Todo pasaba siempre en el mismo segundo | Se espera un rato al azar |
| Va a por el cubo | El cubo casi no cambiaba de sitio: a ciegas acertaba 9 de 10 | Se mueve más, y se compara con hacerlo de memoria |
| Mira lo que aparece | Aparecía de frente, y bastaba con no moverse | Aparece siempre a un lado |

Y tres falsos fracasos, en los que el cerebro no tenía la culpa:

| Parecía que… | Y era que… | Ahora |
|---|---|---|
| No aprende a sentarse erguido: se vence de lado | El cuerpo tenía hacia los lados la mitad de fuerza que una persona | Corregido en el módulo del cuerpo ([megidragon/trainig-physics-simulator#6](https://github.com/megidragon/trainig-physics-simulator/pull/6), sin integrar todavía) |
| No aprende a no soltar lo que le dan | Notaba como una corrección que alguien le abriera la mano para dárselo, y aprendía a abrirla | Lo que le mueve otro para preparar la prueba no lo nota como un error |
| Lo mismo, otra vez | El maestro solo le ayudaba cuando ya se le había caído: le enseñaba a cerrar una mano vacía | Le aprieta la mano en cuanto afloja, con la cosa todavía dentro |

## Las lecciones

`python -m entrenamiento.fisica lecciones` cuenta cada una, con lo que se puede cambiar en ella.

| Lección | Qué tiene que hacer | Cómo está |
|---|---|---|
| `cabeza` | Dejar la cabeza derecha mientras la silla se inclina | Sentado, con correa |
| `mirar` | Volver la cara hacia lo que aparece | Sentado, con correa |
| `tocar` | Llevar la mano a lo que le ofrecen | Sentado, con correa |
| `agarrar` | Cerrar la mano y sostener un palito. Primero se lo ponen dentro, como a un bebé (`le_abren`) | Sentado, con correa |
| `boca` | Llevarse el pan a la boca y abrirla | Sentado, con correa |
| `tronco` | Volver a ponerse derecho | Sentado, sin correa |
| `seguir` | Que la mano vaya con algo que se mueve | Sentado, con correa |
| `elegir` | Comer lo que huele a pan y dejar lo podrido | Sentado, con correa |
| `recordar` | Tocar donde estaba algo que ya se llevaron | Sentado, con correa |
| `comer` | Coger pan de la mesa y comérselo | Ante una mesa |
| `mover` | Llevar un cubo a la bandeja y soltarlo | Ante una mesa |
| `de_pie` | Sostenerse. Primero le sujetan el andador para que no ruede (`freno`) | De pie, con un andador |
| `pasos` | Dar pasos | De pie, casi sin peso |
| `andar` | Avanzar | De pie, con más peso |
| `ir` | Caminar hasta una meta que ve | De pie, con un andador |
| `buscar` | Darse la vuelta y encontrar lo que huele pero no ve | De pie, con un andador |
| `dormir` | Dormirse a oscuras y con sueño, y despertar con la luz | Acostado |

## La escalera de objetivos

Un **objetivo** es una lección, con una dificultad y una nota de aprobado. La escalera los pone en orden, y no se acaba nunca:

> **Siempre hay al menos tres objetivos por delante del que se practica.** Cuando se supera uno y empieza el siguiente, se crean los que falten.

Vienen de dos sitios:

- **Pensados a mano**, en [escalera.toml](../entrenamiento/fisica/escalera.toml). Son los que de verdad añaden algo: una tarea distinta, o dos cosas sabidas a la vez.
- **Creados por el programa**, cuando no quedan bastantes: la lección que menos veces se ha subido, un paso más difícil. Antes comprueba que el experto pueda y que un cuerpo inerte no. Son de cada alumno y se guardan con él.

Los segundos hacen que la escalera siga aunque nadie piense nada, pero solo pulen lo que ya sabe. **Cuando quedan pocos pensados a mano, hay que pensar más.**

Si algo no le sale:

| Pasa que… | Entonces |
|---|---|
| En seis etapas no mejora | Se le pone delante lo mismo, más fácil |
| Ya no se puede hacer más fácil | Se aparca y sigue por otra rama. Vuelve a intentarlo cuando supere otro |
| Suspende dos veces seguidas algo que ya había superado | Deja de estar superado y vuelve a tocarle |
| Está atascado en todo | Se para y lo dice |

## Cómo definir un objetivo nuevo

### 1. Decidir qué añade

Un buen objetivo añade **una sola cosa** a lo que ya sabe. Estas son las direcciones en las que puede crecer una tarea. Conviene ir alternándolas, para que la escalera sea variada además de difícil:

| Dirección | De… a… | Ideas para más adelante |
|---|---|---|
| Menos apoyo | Alguien lo sujeta → nadie | Sentarse sin respaldo. Andar sin andador |
| Más variedad | Siempre igual → cada vez distinto | Cosas de otra forma, otro tamaño y otro peso |
| Más exigencia | Despacio y cerca → rápido, preciso, más rato | Dejar una cosa sobre un punto pequeño |
| Dos cosas a la vez | Por separado → juntas | Caminar llevando algo en la mano |
| Encadenar | Un gesto → una tarea entera | Ir a la mesa, coger el pan, sentarse y comer |
| Depende de algo | Siempre lo mismo → según lo que vea, huela u oiga | Coger el cubo claro y dejar el oscuro. Parar si suena un pitido |
| Esperar y recordar | Ahora → dentro de un rato | En cuál de las dos cajas estaba |
| Usar cosas | La mano → un objeto que mueve otro | Acercar algo con un palo. Abrir un cajón. Apilar |
| Con otros | Solo → mirando a otro | Repetir lo que hace otro cuerpo delante de él |
| Decidir él | Se le dice qué toca → lo que necesite | Una habitación con comida, agua y cama, sin maestro: comer con hambre y acostarse con sueño |

La última es hacia donde va todo lo demás: es lo que tendrá que hacer solo en Minecraft.

Para el orden ayuda mirar a los bebés: sostener la cabeza, agarrar, sentarse, ponerse de pie agarrado, comer solo, caminar.

### 2. Lo mismo, con otra dificultad

Si basta con cambiar una lección que ya existe, es un bloque en [escalera.toml](../entrenamiento/fisica/escalera.toml), sin tocar código:

```toml
[[objetivo]]
nombre = "agarrar-largo"
leccion = "agarrar"
dificultad = { sostiene = 12.0 }
necesita = ["agarrar"]
ensena = "Aguantar una cosa un buen rato, aunque se le canse la mano."
```

`python -m entrenamiento.fisica lecciones` dice qué se puede cambiar en cada una. En `necesita` van solo los imprescindibles: así, quien se atasque en una rama puede seguir por otra. Con `sin_correa = true` o `sin_cuello = true` tiene que aguantarse él mientras hace lo demás, y es la forma más barata de pedirle dos cosas a la vez.

### 3. Una lección nueva

Es una clase en [lecciones.py](../entrenamiento/fisica/lecciones.py). Esta es `cabeza`, entera:

```python
class Cabeza(Ofrecida):
    """La silla se inclina despacio adelante y atrás, y la cabeza tiene que quedar derecha."""
    nombre, titulo = 'cabeza', 'Sostener la cabeza'
    aprende, sujeta = ('cuello',), CORREA              # lo que mueve él, y lo que el maestro no suelta nunca
    segundos, aprobado, depende = 40.0, 0.8, True      # lo que dura el examen, con cuánto se aprueba, y si hay que mirar
    vaiven = 12.0                                      # una dificultad…
    crece = dict(vaiven=(4.0, 24.0, 4.0))              # …y cómo crece: de cuánto en cuánto, la más difícil y la más fácil

    def guion(self):                                   # qué quiere el maestro y qué pasa alrededor, turno a turno
        self.ofrecer([0.9, 0.0, 1.3])
        t0 = float(self.rng.uniform(0, 8))             # el azar sale siempre de self.rng
        while True:
            a = math.radians(self.vaiven) * math.sin(2 * math.pi * (self.m.t + t0) / 8.0) * min(1.0, self.m.t / 2.0)
            self.postura.update(tronco=a, cuello=-a)
            yield

    def medir(self, m):                                # qué pasó de verdad, con los medidores del simulador
        if m.t > 2.0:
            self.va_bien(m.medidas['cabeza']['logrado'] > 0)
            self.apuntar('derecha', m.medidas['cabeza']['logrado'])

    def nota(self):                                    # de 0 a 1
        return self.media('derecha')
```

Con eso ya es una lección. Falta ponerla en la escalera, como en el paso 2. Lo que hay que cuidar:

- **Se mide lo que ocurrió, no lo que quería el maestro.** `m.medidas` sale de los medidores del simulador.
- **Que no hacer nada no dé puntos.** Si cuenta dos cosas, la nota es la peor de las dos, como en `elegir` y `dormir`.
- **Que haya que mirar.** Las cosas cambian de sitio y las esperas son al azar (`self.espera()`).
- **Que el maestro pueda.** El guion es también la demostración: si el maestro no la hace bien, nadie la aprenderá.
- **Lo que no sabe el simulador**, como olores, sabores y sonidos, se pone en `self.siente`, con los campos de [INTERFAZ.md](INTERFAZ.md#la-observación-y-la-acción).

### 4. Una escena nueva

Si faltan cosas o el cuerpo tiene que empezar de otra manera, se añade al módulo `cuerpo-humano` del simulador. Su [README](https://github.com/megidragon/trainig-physics-simulator/blob/main/cuerpo-humano/README.md#cambiarlo) explica cómo. Para juntar escenas que ya existen, un experimento puede sumar otros modelos con `[[agrega]]`.

### 5. Comprobarlo antes de usarlo

```bash
python -m entrenamiento.fisica mostrar agarrar-largo
python -m entrenamiento.fisica comprobar agarrar-largo
python -m entrenamiento.fisica.prueba_escalera
```

La primera, para verlo. La segunda dice si sirve, y si no, por qué:

| Dice que… | Qué hacer |
|---|---|
| Un cuerpo que no hace nada saca puntos | Buscar qué se está regalando |
| El maestro no aprueba | El guion está mal |
| El experto no aprueba | Es demasiado difícil para estos músculos, o el [experto](../entrenamiento/fisica/experto.py) no sabe hacerlo todavía |
| De memoria se aprueba | Que las cosas cambien más. Si de verdad no hay que mirar, `depende = false` |

Los resultados quedan en `varas.json`, que se sube con el resto. Solo se vuelve a medir lo que cambia: añadir una lección o una escena no toca las demás.

## Qué no puede hacer este cuerpo

- **El brazo se mueve en un solo plano**, hacia delante y hacia arriba. Lo que tenga que tocar va delante del hombro, entre 28 y 48 cm.
- **Un solo tendón cierra toda la mano.** No puede coger algo entre dos dedos.
- **La cadera no gira.** Para cambiar de rumbo, el andador va hacia donde mira la cara.
- **De pie necesita el andador.** El experto tampoco sabe equilibrarse sin él: con el andador llevando un 10 % del peso, en vez de un 30 %, avanza menos de la mitad que el maestro. Para seguir subiendo por ahí hace falta antes un experto que sepa.
- **No hay sonidos ni olores en el simulador.** Los pone cada lección.

## Los archivos

Están en [entrenamiento/fisica/](../entrenamiento/fisica/):

| Archivo | Qué hace |
|---|---|
| `__main__.py` | Las órdenes |
| `enlace.py` | Lanza el simulador y conversa con él |
| `escena.py` | Una escena en marcha: separa lo que siente el alumno de lo que solo sabe el maestro |
| `modelo.py` | La geometría del cuerpo, leída del simulador |
| `maestro.py` | La mano del maestro: con cuánta fuerza lleva cada articulación, y cómo se alcanza, se mira y se camina |
| `leccion.py` | Cómo es una lección y cómo se vive |
| `lecciones.py` | Las lecciones |
| `alumnos.py`, `experto.py` | Quién mueve el cuerpo: el cerebro, o alguien con quien compararlo |
| `examen.py` | Los exámenes, y lo que vale cada nota. Lo medido se guarda en `varas.json` |
| `escalera.py`, `escalera.toml` | Los objetivos, y qué toca ahora |
| `escuela.py`, `informe.py` | Las etapas de un alumno, y su informe |
| `recetas.py`, `recetas/` | De qué cerebro nace un alumno nuevo |
| `prueba_escalera.py` | Comprueba la escalera y la escuela con un alumno de mentira, sin simulador |
