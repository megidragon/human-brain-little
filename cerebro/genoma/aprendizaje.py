# -*- coding: utf-8 -*-
"""
Lo que hizo falta para que el cerebro aprenda (docs/ESTUDIO_APRENDIZAJE.md).

El genoma anterior no podía aprender un movimiento por premio: el premio no destacaba sobre el fondo, la
corteza motora no mandaba sobre un músculo sin mandar a la vez sobre su antagonista, la homeostasis de cada
neurona de la cadena motora borraba en un minuto cualquier cambio sostenido, y la regla de premio no llegaba
a las neuronas que deciden el movimiento.  Este módulo reúne los cambios del genoma que lo arreglan; los del
motor (las reglas que callan, el peso lento y la consigna aprendida) están en Cerebro.activar_memoria, y
`MEMORIA` son sus valores para este genoma.

`construir_genoma(aprende=False)` da el genoma anterior, sin nada de esto: los cerebros guardados con él
(los que no dicen `variante` en su meta.txt) siguen cargándose y viviendo como antes.

1. La vía del premio.  Las fibras del gusto en reposo disparan a 0,3 Hz (antes 3): con la boca vacía casi
   callan (Frank 1973, fibras del nervio de la cuerda del tímpano: espontánea de 0,1 a 1 Hz), y una gota
   dulce destaca diez veces más.  El dulce y el umami pesan el triple sobre el hipotálamo lateral y el
   pedunculopontino, que son los que excitan a las neuronas de dopamina.
2. La capa de salida de la corteza motora dispara en ráfagas (las piramidales de proyección subcortical de
   L5 son de ráfaga intrínseca: Connors y Gutnick 1990), con recuperación lenta: episodios de unas diez
   espigas separados por silencios.  Son los movimientos espontáneos sobre los que puede actuar el premio.
3. Una capa de interneuronas premotoras en la médula, entre la corteza motora y las motoneuronas (la mayor
   parte de la vía corticoespinal termina en interneuronas: Lemon 2008).  Un grupo excitador por músculo y
   un grupo de interneuronas inhibidoras Ia que frena al antagonista (el medio centro).  La corteza llega
   a ella con dos mapas del cuerpo, el de los flexores y el de los extensores, así que puede doblar o
   estirar una articulación; antes excitaba por igual a los dos músculos.
4. La cadena medular no tiene homeostasis en el adulto (premotoras, Ia y motoneuronas): transmite la orden
   que le llega en vez de volver cada una a su tasa.  Las motoneuronas tienen menos ruido propio (0,2): lo
   que disparan es lo que se les manda.  Las interneuronas del reflejo de retirada callan en reposo (0,2 Hz) y
   también tienen poco ruido propio: lo poco que disparan se lo dan las fibras del dolor, y un estímulo nocivo
   las enciende; las fibras del dolor se reparten más sobre ellas y pesan 1,5 veces sobre las motoneuronas, para que el reflejo conserve su fuerza.
5. El umbral de reclutamiento de los músculos es el reposo más una desviación del ruido de disparo (antes
   media): un cuerpo quieto no tiembla.
"""
import dataclasses
import os

from .base import TIPOS
from .salidas import SEGMENTOS

# tipos de neurona que solo existen en esta variante (Red.firma no los cuenta en la anterior)
TIPOS_NUEVOS = ('PIR_ET_R', 'MOTO_S', 'GLU_S')
TIPOS['PIR_ET_R'] = dataclasses.replace(TIPOS['PIR_ET'], nombre='PIR_ET_R', abcd=(0.002, 0.2, -50.0, 0.5))
TIPOS['MOTO_S'] = dataclasses.replace(TIPOS['MOTO'], nombre='MOTO_S', ruido=0.2)
TIPOS['GLU_S'] = dataclasses.replace(TIPOS['GLU'], nombre='GLU_S', ruido=0.2)

TASA_GUSTO = 0.3         # Hz en reposo de las fibras del gusto
PESO_DULCE = 3.0         # factor del dulce y el umami sobre el hipotálamo lateral y el pedunculopontino
TASA_DEGLUCION = 0.06    # Hz en reposo del generador de la deglución (antes 1).  Dispara en ráfagas, y cada ráfaga
                         # es una deglución: con las fibras del gusto calladas, su homeostasis solo alcanza una tasa
                         # de reposo a base de degluciones sin motivo.  Con 0,06 Hz son pocas y lo dulce la dispara igual
TASA_ASTA = 0.2          # Hz en reposo de las interneuronas del reflejo de retirada
SIGMA_RETIRADA = 0.08    # dispersión de las fibras del dolor sobre ellas (antes 0,03): el miembro entero se retira
PESO_RETIRADA = 1.5      # factor de su peso sobre las motoneuronas: calladas en reposo, el reflejo conserva su fuerza
K_RUIDO = 1.0            # umbral de reclutamiento de los músculos, en desviaciones del ruido de disparo
PREMOTORA, IA = 'med.premotora.{h}.glu', 'med.ia.{h}.GABA'
PREMOTORA_B = 'med.premotora.{h}.brazo'            # con «prb», las del cuello y el brazo


# ---------------------------------------------------------------------------------------------------------
# Aprender de la guía (docs/ESTUDIO_APRENDIZAJE.md, apartados 15 a 17).  Cuando alguien lleva una articulación,
# el cerebro lo nota por la carga de sus músculos y aprende a adelantarse:
#   ib     peso del reflejo tendinoso: los órganos tendinosos de Golgi (fibras Ib), un grupo por músculo,
#          frenan a su músculo y excitan al antagonista.  El músculo que se opone a la guía queda cargado y
#          cede: la intención del cerebro sigue a la guía.
#   zonas  microzonas del cerebelo, una por músculo: la oliva de la microzona recibe la carga del antagonista
#          (el error que esa microzona corrige), su fibra trepadora deprime las fibras paralelas activas en
#          ese momento y el núcleo de la microzona manda, por el núcleo rojo, sobre el músculo.  Es el
#          aprendizaje por error de retroalimentación (Kawato 1987): el reflejo corrige y el cerebelo aprende
#          a adelantarse.
#   err    peso de la carga sobre la oliva;  cfw  de la fibra trepadora;  col  de sus colaterales al núcleo;
#   pfw, pfeta  peso y ritmo de las fibras paralelas;  pcn  Purkinje sobre el núcleo;  nuc  reposo del núcleo;
#   nr     núcleo sobre el relevo del núcleo rojo;  sal  relevo sobre las premotoras y las interneuronas Ia;
#   hz     homeostasis adulta de la microzona (0: no borra lo aprendido)
#   trig   vía trigémino-olivar: el error de la cara (soplo en la córnea) llega a la oliva; faltaba y sin ella
#          el condicionamiento del parpadeo es imposible (Freeman y Steinmetz 2011)
#   pre    parte de la descarga Ib de la contracción propia que se filtra antes de llegar a sus dianas (inhibición
#          presináptica: Zytnicki y cols. 1990; Lafleur y cols. 1992).  Sin el filtro, el reflejo y la oliva tomaban
#          por error cada movimiento enérgico del propio cerebro (la oliva no responde al movimiento propio:
#          Gellman, Gibson y Houk 1985)
#   ib_base  reposo de los órganos tendinosos: callados sin carga (a 2 Hz metían ruido en la capa premotora)
#   vlm, vlk  la salida de cada microzona llega a la corteza que manda ese músculo (interpósito -> tálamo
#          ventrolateral -> M1, en una proyección): el cerebelo actúa sobre los miembros a través de la corteza,
#          como en el humano, y la corteza sabe lo que el cerebelo mueve (el premio puede reforzarla)
#   sal, salk, salia  la vía directa a la médula (rubroespinal), pequeña como en el humano (Nathan y Smith 1982).  Es
#          la que enseña con la guía y la que le quita el mando a la corteza: la homeostasis del desarrollo reparte la
#          excitación de cada premotora entre sus entradas.  Con sal=0,6 la corteza perdía nueve décimas de su mando y
#          el premio no enseñaba; con 0,3 conservaba la mitad y la guía dejaba un ajuste pequeño que se saturaba en la
#          primera sesión.  Con 0,1 la guía no enseña y el premio enseña cuatro veces más (la fuerza del músculo crece
#          con el cuadrado de la orden): estudio, apartados 21 y 22
#   cstk, pmk  sinapsis corticoespinales por premotora (antes 12) y de cada premotora sobre su músculo (antes 10).  La
#          homeostasis del desarrollo deja a cada neurona de la médula en su tasa de reposo, así que el mando de la corteza
#          sobre un músculo es la parte que le toca de esa excitación.  Con el doble, la misma orden de M1 mueve las
#          motoneuronas un tercio más (de 6,9 a 8,4 Hz con la consigna en 4) y el codo el doble; con el triple no gana más
#   zmin   neuronas mínimas por microzona en la oliva, las Purkinje, el núcleo y el relevo (al 10 % salían 2, 10, 4 y 3)
#   nsim   neuronas mínimas por órgano en la salida simpática (al 10 % salían 2)
#   rojo, pint  ensayados, no adoptados
#   aud, auds, som, tc   ganancia y finura de los relevos sensoriales: ensayados sin efecto, no adoptados
# La variable de entorno CEREBRO_GUIA="k=v,..." sustituye estos valores en los ensayos (vacía: sin la guía).
GUIA_ADOPTADA = dict(ib=0.3, zonas=1.0, nr=0.05, pfw=0.1, sal=0.1, pcn=0.5, nuc=5.0, cfw=0.1, col=0.15, trig=0.08,
                     pre=1.0, ib_base=0.2, zmin=12, nsim=12, vlm=0.2, vlk=8, cstk=24, pmk=20)


def _guia():
    import os
    txt = os.environ.get('CEREBRO_GUIA')
    if txt is None:
        return dict(GUIA_ADOPTADA)
    return {k: float(v) for k, v in (x.split('=') for x in txt.split(',') if '=' in x)}


def _ensayo():
    """CEREBRO_ENSAYO="k=v,...": opciones de ensayo que se suman a las adoptadas (sin la variable, nada cambia).
      pdir   factor del freno directo del estriado sobre la dopamina (accumbens dMSN -> ATV; caudado y putamen -> SNc)
      pdis   factor de la desinhibición (accumbens dMSN -> neuronas GABA del ATV)"""
    import os
    txt = os.environ.get('CEREBRO_ENSAYO', '')
    return {k: float(v) for k, v in (x.split('=') for x in txt.split(',') if '=' in x)}


GUIA = _guia()
GUIA.update(_ensayo())
TENDON = 'ent.tendon.{h}.cuerpo'
OLIVA_Z, PURK_Z, NUC_Z, MLI_Z = 'bul.oliva.{h}.zonas', 'cbl.zonas.{h}.purkinje', 'cbl.zonas.{h}.nucleo', 'cbl.zonas.{h}.mli'
ROJO_Z = 'mes.rojo.{c}.zonas'      # el núcleo rojo del otro lado: su vía vuelve a cruzar hasta la médula
if GUIA.get('pint'):
    # ENSAYO: la capa premotora ajusta su tasa con su umbral (homeostasis intrínseca), no escalando sus sinapsis:
    # con el escalado, cada entrada nueva (la del cerebelo) le quita mando a la corteza
    TIPOS_NUEVOS += ('GLU_P',)
    # «pnm», «mnm»: parte lenta (NMDA) de sus entradas.  Con la de las demás neuronas (1), respondían a los golpes sincronizados y
    # casi nada a una orden sostenida: el ruido de la microzona, un 12 % de su orden, llegaba a las premotoras como un 43 %
    # «dpr»: su adaptación.  Con la de las demás (8), a una orden sostenida respondían al principio y luego se callaban
    TIPOS['GLU_P'] = dataclasses.replace(TIPOS['GLU'], nombre='GLU_P', homeo='intrinseca', ruido=GUIA.get('pru', 1.0),
                                         nmda=GUIA.get('pnm', TIPOS['GLU'].nmda), abcd=TIPOS['GLU'].abcd[:3] + (GUIA.get('dpr', TIPOS['GLU'].abcd[3]),))
if GUIA.get('prb'):
    # ENSAYO: las premotoras del cuello y del brazo (segmentos cervicales) y las de la boca, aparte de las de las piernas y el tronco.  El
    # brazo tiene que sostener una postura contra su peso («pnmb», «dprb»: entrada lenta y poca adaptación, 2,3 veces la fuerza que hace
    # falta para llegar a la boca y la mitad de temblor que subiendo solo los pesos: p119_cadena.py); a las piernas esas mismas neuronas les
    # estropean el paso (tres veces más ancho que el del maestro y distinto cada minuto: p113_aprende.py)
    TIPOS_NUEVOS += ('GLU_B',)
    TIPOS['GLU_B'] = dataclasses.replace(TIPOS['GLU'], nombre='GLU_B', homeo='intrinseca', ruido=GUIA.get('pru', 1.0),
                                         nmda=GUIA.get('pnmb', 20.0), abcd=TIPOS['GLU'].abcd[:3] + (GUIA.get('dprb', 2.0),))
if GUIA.get('mint'):
    # ENSAYO: lo mismo en las motoneuronas del cuerpo.  El escalado las dejaba en 0,27 de su entrada y a las premotoras en
    # 0,12: entre las dos, la orden entera de una microzona movía el músculo 1 o 2 Hz (p111_zonas.py).  En la médula
    # embrionaria la actividad motora se recupera cambiando la excitabilidad de la célula, no escalando las sinapsis
    # (Wilhelm, Rich y Wenner 2009)
    TIPOS_NUEVOS += ('MOTO_I',)
    TIPOS['MOTO_I'] = dataclasses.replace(TIPOS['MOTO_S'], nombre='MOTO_I', homeo='intrinseca', ruido=GUIA.get('mru', 0.2),
                                          nmda=GUIA.get('mnm', TIPOS['MOTO_S'].nmda))
if GUIA.get('resp') or GUIA.get('vis'):
    # las motoneuronas del diafragma y las de los ojos: su orden crece con lo que les llega, en vez de repartirse siempre las mismas espigas
    TIPOS_NUEVOS += ('MOTO_F',)
    TIPOS['MOTO_F'] = dataclasses.replace(TIPOS['MOTO_S'], nombre='MOTO_F', homeo='intrinseca')
if GUIA.get('zonas'):
    # el relevo del núcleo rojo: poca adaptación (como las neuronas de los núcleos del cerebelo) y reposo bajo
    TIPOS_NUEVOS += ('GLU_Z',)
    TIPOS['GLU_Z'] = dataclasses.replace(TIPOS['DCN'], nombre='GLU_Z', tasa=3.0, clase='glu', nmda=GUIA.get('rnm', TIPOS['DCN'].nmda),
                                         doc='núcleo rojo magnocelular: relevo de poca adaptación')
if GUIA.get('nfs'):
    # ENSAYO: el núcleo y el rojo de las microzonas, de disparo gradual (como las de disparo rápido) en vez de con la dinámica del
    # tálamo, que rebota en ráfagas y pasa de callada a muchas espigas de golpe
    TIPOS_NUEVOS += ('DCN_Z',)
    TIPOS['DCN_Z'] = dataclasses.replace(TIPOS['DCN'], nombre='DCN_Z', abcd=TIPOS['PURK'].abcd)
    TIPOS['GLU_Z'] = dataclasses.replace(TIPOS['GLU_Z'], abcd=TIPOS['PURK'].abcd)
if GUIA.get('pznm'):
    # ENSAYO: parte lenta (100 ms) de las fibras paralelas sobre las Purkinje de las microzonas y sus interneuronas.  Las
    # granulosas detectan coincidencias y disparan a golpes con el ritmo de la corteza (variación de 0,85 en 10 ms; al azar,
    # 0,10); con sinapsis rápidas cada golpe pasaba al núcleo y a los músculos (p115_sincronia.py)
    TIPOS_NUEVOS += ('PURK_Z', 'MLI_Z')
    TIPOS['PURK_Z'] = dataclasses.replace(TIPOS['PURK'], nombre='PURK_Z', nmda=GUIA['pznm'])
    TIPOS['MLI_Z'] = dataclasses.replace(TIPOS['MLI'], nombre='MLI_Z', nmda=GUIA['pznm'])
if GUIA.get('paso'):
    # el marcapasos de la marcha: ráfagas con recurrencia y cansancio lento (p98_medios_centros.py); callado sin impulso
    TIPOS_NUEVOS += ('RITMO_M',)
    TIPOS['RITMO_M'] = dataclasses.replace(TIPOS['RITMO'], nombre='RITMO_M', abcd=(0.004, 0.2, -50.0, 2.0), tasa=60.0, ruido=0.2, nmda=5.0, sesgo=GUIA.get('pses', 5.0),
                                           doc='medio centro del generador de la marcha (médula lumbar)')
if GUIA.get('mus'):
    # relevo del sentido muscular: con el objetivo y el ruido del tálamo corriente, la regulación dejaba las entradas en el
    # 4 % y casi todo lo que disparaba era ruido propio
    TIPOS_NUEVOS += ('TC_M',)
    TIPOS['TC_M'] = dataclasses.replace(TIPOS['TC'], nombre='TC_M', tasa=GUIA.get('mtasa', 20.0), ruido=GUIA.get('mruido', 1.0),
                                        doc='tálamo-cortical del sentido muscular: disparo sostenido, poco ruido')
if GUIA.get('vsc'):
    # el relevo de la copia del generador hacia el cerebelo: responde al ritmo y poco a cada espiga; una parte, más lenta
    TIPOS_NUEVOS += ('GLU_V', 'GLU_VL')
    TIPOS['GLU_V'] = dataclasses.replace(TIPOS['GLU'], nombre='GLU_V', ruido=0.5, nmda=GUIA.get('vnm', 1.0), doc='neurona del tracto espinocerebeloso ventral')
    TIPOS['GLU_VL'] = dataclasses.replace(TIPOS['GLU'], nombre='GLU_VL', ruido=0.5, nmda=GUIA.get('vnml', 12.0), doc='neurona del tracto espinocerebeloso ventral, de entrada lenta')
MAPA_M = 'tálamo-cortical, mapa muscular: '        # las que explora y ajusta el premio (Cerebro.activar_memoria, explora_mapa)
RELEVO_M, TALAMO_M = 'bul.musculo.{h}.glu', 'tal.vpl.{h}.musculo'
CENTRO, FRENO, COPIA = 'med.marcha.{h}.centro', 'med.marcha.{h}.freno', 'med.espinocerebelosa.{h}.'
# «cabz»: ENSAYO, microzonas de la cabeza.  La boca se abre y se cierra con el núcleo motor del trigémino y la cabeza gira con el
# esternocleidomastoideo del otro lado (núcleo del accesorio); ninguno estaba entre los músculos de la médula y ninguno tenía microzona
# ni señal de error: por mucho que el maestro abriese la boca del alumno, no podía aprenderlo (p121_posturas.py).
# Cada microzona, su diana (población y tramo).  Van por parejas de contrarios: 0-1 y 2-3
CABEZA = ['boca_abre', 'boca_cierra', 'giro_propio', 'giro_ajeno']
DIANA_C = [('sal.masticacion.{h}.V', (0.5, 1.0)), ('sal.masticacion.{h}.V', (0.0, 0.5)), ('sal.cuello.{h}.XI', (0.0, 0.5)), ('sal.cuello.{c}.XI', (0.0, 0.5))]
TENDON_C, OLIVA_C, PURK_C, NUC_C = 'ent.tendon.{h}.cabeza', 'bul.oliva.{h}.cabeza', 'cbl.cabeza.{h}.purkinje', 'cbl.cabeza.{h}.nucleo'
RELEVO_C, PREM_C, FRENO_C = 'pon.reticular.{h}.cabeza', 'bul.premotora.{h}.cabeza', 'bul.premotora.{h}.freno_cabeza'
BRAZO = ('cuello', 'hombro', 'codo', 'muneca', 'dedos_mano')        # los que llevan «bsal» y «brec»
VIA_BRAZO = 'recurrencia del grupo premotor (cuello y brazo)'
HUSO, POSTURA = 'ent.huso.{h}.cuerpo', ('tronco', 'cuello')         # las fibras Ia del reflejo de estiramiento («mio»), y en qué músculos
ORDEN = [f'{x}_flexor' for x in SEGMENTOS] + [f'{x}_extensor' for x in SEGMENTOS]

# Valores de Cerebro.activar_memoria para este genoma (los de la sesión en la que aprendió frente a su
# control: estudios/aprendizaje, p32 y p33).  La consigna la aprenden las neuronas de salida de la corteza
# motora primaria.  La velocidad de la consigna era 0,003; con 0,01 el operante aprende lo mismo en la tercera parte
# del tiempo y el control acoplado sigue sin aprender (estudio, apartado 21: p74_c0.01).
# sube_da: la compuerta de la marca se cierra en cuanto la dopamina empieza a subir.  Sin eso cada gota reforzaba la
# reacción a la gota (la corteza de la cara sube un 10-14 % en las cuatro décimas siguientes) y, como la consigna se
# reparte, se lo quitaba a los miembros: lo que aprendía una parte del cuerpo se borraba al premiar otra.
MEMORIA = dict(n_rafaga=3, banda_da=0.5, banda_na=0.5, tau_vuelta_s=600.0, tau_cons_s=40.0, tau_permiso_s=10.0,
               k_permiso=1.0, banda_global=0.46, media_da_s=60.0, consigna=0.01, sube_da=0.15,
               consigna_pobs='ctx.m1.*.L5_ET')
# CEREBRO_MEMORIA="k=v,..." cambia estos valores en los ensayos
for _kv in filter(None, os.environ.get('CEREBRO_MEMORIA', '').split(',')):
    MEMORIA[_kv.split('=')[0].strip()] = float(_kv.split('=')[1])


def _corticonuclear():
    """Los canales por los que una Purkinje frena al núcleo de su microzona, y su peso: el rápido («pcn») y el lento («pcl», ENSAYO).

    A cada neurona del núcleo le llegan 20 Purkinje, y las de una microzona, que comparten las fibras paralelas, disparan algo
    sincronizadas (correlación de 0,1 entre 5 y 40 Hz).  Al sumar 20, esa sincronía se multiplica hasta 0,7: con la inhibición rápida
    todo el núcleo latía a la vez y la orden de una postura, que en las Purkinje era 9 veces su ruido, salía del núcleo en 3,6 y llegaba
    a las motoneuronas en 1,5.  Con la lenta el núcleo sigue la media de las Purkinje y no sus golpes: 16 en el núcleo y 7 en las
    motoneuronas; el codo distingue 9 posturas en vez de 2 o 3 (p119_cadena.py, curva=1; p122_ritmo.py).  En el núcleo de verdad, con
    las Purkinje disparando a decenas de Hz, el GABA que rebosa de sus botones deja también una inhibición sostenida (Telgkamp y cols. 2004)."""
    return [(c, GUIA.get(k, v)) for c, k, v in (('inh', 'pcn', 0.15), ('inh_lenta', 'pcl', 0.0)) if GUIA.get(k, v) > 0]


def _separa_brazo(G):
    """Las proyecciones de y hacia las premotoras se escriben para una sola capa de 20 grupos (ORDEN); aquí se reparten entre las dos
    poblaciones de «prb».  En ORDEN, por cuartos: flexores de piernas y tronco, flexores del brazo, extensores de lo primero y del brazo."""
    capa = {PREMOTORA.format(h=h): h for h in 'ID'}

    def trozos(a, b):                     # los cuartos que toca [a, b): (brazo, desde, hasta)
        return [(q % 2, max(a, q / 4.0), min(b, (q + 1) / 4.0)) for q in range(4) if min(b, (q + 1) / 4.0) - max(a, q / 4.0) > 1e-9]

    def en_su_capa(brazo, a, b):          # ese trozo, en la población que le toca
        q = int((a + b) * 2.0)
        return tuple(2.0 * (x - q / 4.0) + 0.5 * (q // 2) for x in (a, b))

    def parte(rango, otro, a, b):         # con reparto topográfico, lo que en `rango` le toca al trozo [a, b) de `otro`
        k = (rango[1] - rango[0]) / (otro[1] - otro[0])
        return rango[0] + (a - otro[0]) * k, rango[0] + (b - otro[0]) * k
    nuevas = []
    for pr in G.proys:
        if pr.origen not in capa and pr.destino not in capa:
            nuevas.append(pr)
            continue
        mapa = pr.sigma < 1.0
        for br, a, b in trozos(*(pr.d if pr.destino in capa else pr.o)):
            c = {}
            if pr.destino in capa:
                c.update(d=en_su_capa(br, a, b), destino=(PREMOTORA_B if br else PREMOTORA).format(h=capa[pr.destino]), sigma=pr.sigma * 2.0 if mapa else pr.sigma)
                o = parte(pr.o, pr.d, a, b) if mapa else pr.o
                if pr.origen in capa:
                    (bo, x, y), = trozos(*o)
                    c.update(o=en_su_capa(bo, x, y), origen=(PREMOTORA_B if bo else PREMOTORA).format(h=capa[pr.origen]))
                else:
                    c.update(o=o)
            else:
                c.update(o=en_su_capa(br, a, b), origen=(PREMOTORA_B if br else PREMOTORA).format(h=capa[pr.origen]), d=parte(pr.d, pr.o, a, b) if mapa else pr.d)
            nuevas.append(dataclasses.replace(pr, **c))
    G.proys = nuevas


def poblaciones(G):
    for h in 'ID':
        G.pobs[f'ent.gusto.{h}.ganglios'].extra['tasa_base'] = TASA_GUSTO
        G.pobs[f'ctx.m1.{h}.L5_ET'].tipo = 'PIR_ET_R'
        mot = G.pobs[f'sal.medular.{h}.motoneuronas']
        mot.tipo = 'MOTO_I' if GUIA.get('mint') else 'MOTO_S'
        mot.homeostasis = 0.0
        G.pobs[f'med.asta.{h}.flexora'].tasa = TASA_ASTA
        G.pobs[f'bul.deglucion.{h}.glu'].tasa = TASA_DEGLUCION
        G.pobs[f'med.asta.{h}.flexora'].tipo = 'GLU_S'
        if GUIA.get('resp'):
            # el centro respiratorio no se acostumbra a la falta de aire: sin homeostasis en el adulto, como el termostato
            fren = G.pobs[f'sal.respiracion.{h}.frenico']
            fren.tipo = 'MOTO_F'
            G.pobs[f'bul.prebotzinger.{h}.ritmo'].homeostasis = fren.homeostasis = 0.0
    if GUIA.get('prb'):
        for nom, tipo, mio, doc in ((PREMOTORA, 'GLU_P' if GUIA.get('pint') else 'GLU', False, 'de las piernas y el tronco'), (PREMOTORA_B, 'GLU_B', True, 'del cuello y del brazo')):
            G.pob(nom, tipo, 500, 'medula_espinal', grupos=[x for x in ORDEN if (x.rpartition('_')[0] in BRAZO) == mio], forma='columna', n_min=4,
                  tasa=GUIA.get('prt', 1.5), homeostasis=0.0, doc=f'interneuronas premotoras de la médula, {doc}: un grupo por músculo (flexores y después extensores)')
    else:
        G.pob(PREMOTORA, 'GLU_P' if GUIA.get('pint') else 'GLU', 1000, 'medula_espinal', grupos=ORDEN, forma='columna', n_min=4, tasa=GUIA.get('prt', 1.5), homeostasis=0.0,
              doc='interneuronas premotoras de la médula: un grupo por músculo (flexores y después extensores)')
    G.pob(IA, 'GABA', 600, 'medula_espinal', grupos=ORDEN, forma='columna', n_min=4, tasa=3.0, homeostasis=0.0,
          doc='interneuronas inhibidoras Ia: inhibición recíproca del antagonista')
    if GUIA:
        from .salidas import MUSCULOS
        G.pob(TENDON, 'RECEPTOR', 400, 'periferia', grupos=MUSCULOS, forma='columna', n_min=4,
              via='columna dorsal / espinocerebeloso', extra={'tasa_base': GUIA.get('ib_base', 2.0), 'presinaptica': GUIA.get('pre', 0.0)},
              doc='órganos tendinosos de Golgi (fibras Ib): la fuerza que soporta cada músculo; la que produce su\n'
                  'propia contracción se filtra en la médula (inhibición presináptica)')
    if GUIA.get('mio'):
        # ENSAYO: el reflejo de estiramiento del cuello y del tronco.  El de siempre (genoma/tronco.py) llega borroso: la mitad de sus fibras son
        # de los músculos de al lado, así que tensa a la vez al que se estira y a su contrario, y mezcla los husos con los órganos tendinosos
        from .salidas import MUSCULOS
        G.pob(HUSO, 'RECEPTOR', 400, 'periferia', grupos=MUSCULOS, forma='columna', n_min=4, via='raíces dorsales',
              extra={'tasa_base': GUIA.get('iab', 10.0), 'm_min': int(GUIA.get('mion', 40)), 'gamma': GUIA.get('gam', 1.0)},
              doc='husos musculares, terminación primaria (fibras Ia): cuánto se estira cada músculo y cómo de deprisa, para el reflejo de estiramiento')
    if GUIA.get('zonas'):
        hz = GUIA.get('hz', 0.0)          # homeostasis de las microzonas en el adulto: sin ella, lo aprendido se queda
        # neuronas mínimas por microzona: con tres o cuatro (lo que sale al 10 %) la descarga suelta de una sola
        # sacude el músculo entero y el brazo deja de seguir a la corteza
        zx = {'m_min': int(GUIA['zmin'])} if GUIA.get('zmin') else {}     # neuronas mínimas por microzona
        G.pob(OLIVA_Z, 'IO', 400, 'inferior_olive', grupos=ORDEN, forma='columna', n_min=40, extra=dict(zx),
              doc='oliva inferior, parte de los miembros: una microzona por músculo')
        G.pob(PURK_Z, 'PURK_Z' if GUIA.get('pznm') else 'PURK', 2000, 'cb_anterior', grupos=ORDEN, forma='columna', n_min=60, extra=dict(zx), division='cerebelo',
              homeostasis=hz, doc='zona intermedia del cerebelo: células de Purkinje de la microzona de cada músculo')
        if GUIA.get('mli'):
            # ENSAYO: las interneuronas de la capa molecular de las microzonas.  Sin ellas, cada subida y bajada de toda la capa
            # de granulosas movía a la vez todas las Purkinje de las microzonas; el núcleo respondía en bloque y arrastraba a
            # la salida de la corteza motora y a las motoneuronas (correlación por pares de 0,38 y 0,67; sin el núcleo, 0,02 y
            # 0,04: p115_sincronia.py).  Reciben las mismas fibras paralelas y restan lo que es común a todas
            G.pob(MLI_Z, 'MLI_Z' if GUIA.get('pznm') else 'MLI', GUIA.get('mln', 6000), 'cb_anterior', n_min=400, division='cerebelo',
                  doc='zona intermedia del cerebelo: interneuronas estrelladas y en cesta de las microzonas')
        G.pob(NUC_Z, 'DCN_Z' if GUIA.get('nfs') else 'DCN', 800, 'interposed', grupos=ORDEN, forma='columna', n_min=40, extra=dict(zx), division='cerebelo',
              tasa=GUIA.get('nuc', 10.0), homeostasis=hz, doc='núcleo interpuesto: la salida de la microzona de cada músculo')
        G.pob('mes.rojo.{h}.zonas', 'GLU_Z', 600, 'red_nucleus', grupos=ORDEN, forma='columna', n_min=40, extra=dict(zx), tasa=GUIA.get('rojo', 3.0),
              homeostasis=hz, doc='núcleo rojo magnocelular, parte somatotópica: una columna por músculo (rubroespinal)')


        if GUIA.get('cabz'):
            G.pob(TENDON_C, 'RECEPTOR', 160, 'periferia', grupos=CABEZA, forma='columna', n_min=4, via='cn5 / raíces cervicales', extra={'tasa_base': GUIA.get('ib_base', 2.0)},
                  doc='la carga de los músculos que abren y cierran la boca y de los que giran la cabeza')
            G.pob(OLIVA_C, 'IO', 80, 'inferior_olive', grupos=CABEZA, forma='columna', extra=dict(zx), doc='oliva inferior, parte de la cabeza: una microzona por músculo')
            G.pob(PURK_C, 'PURK_Z' if GUIA.get('pznm') else 'PURK', 400, 'cb_posterior', grupos=CABEZA, forma='columna', extra=dict(zx), division='cerebelo', homeostasis=hz,
                  doc='células de Purkinje de las microzonas de la boca y del cuello')
            G.pob(NUC_C, 'DCN_Z' if GUIA.get('nfs') else 'DCN', 160, 'fastigial', grupos=CABEZA, forma='columna', extra=dict(zx), division='cerebelo', tasa=GUIA.get('nuc', 10.0),
                  homeostasis=hz, doc='núcleos del cerebelo: la salida de las microzonas de la boca y del cuello')
            G.pob(RELEVO_C, 'GLU_Z', 120, 'pons', grupos=CABEZA, forma='columna', extra=dict(zx), tasa=GUIA.get('rojo', 3.0), homeostasis=hz,
                  doc='formación reticular pontina: relevo del cerebelo hacia los núcleos motores de la cabeza')
            G.pob(PREM_C, 'GLU_B' if GUIA.get('prb') else 'GLU_P' if GUIA.get('pint') else 'GLU', 200, 'medulla', grupos=CABEZA, forma='columna', tasa=GUIA.get('prt', 1.5), homeostasis=0.0, extra=dict(zx),
                  doc='interneuronas premotoras de la boca y del cuello (formación reticular lateral)')
            G.pob(FRENO_C, 'GABA', 120, 'medulla', grupos=CABEZA, forma='columna', tasa=3.0, homeostasis=0.0, extra=dict(zx),
                  doc='interneuronas que frenan al músculo contrario, en la boca y en el cuello')
            for h in 'ID':
                for pob in (f'sal.masticacion.{h}.V', f'sal.cuello.{h}.XI'):
                    q = G.pobs[pob]
                    q.tipo, q.homeostasis = 'MOTO_I' if GUIA.get('mint') else q.tipo, 0.0
                    q.extra.update(zx)

    if GUIA.get('paso'):
        dos = ('flexor', 'extensor')
        G.pob(CENTRO, 'RITMO_M', 400, 'medula_espinal', grupos=dos, forma='columna', tasa=GUIA.get('ptasa', 60.0), homeostasis=0.0, extra={'m_min': 24, 'innata': True},
              doc='generador de la marcha: los dos medios centros de la pierna, flexor y extensor')
        G.pob(FRENO, 'GABA', 240, 'medula_espinal', grupos=dos, forma='columna', tasa=40.0, homeostasis=0.0, extra={'m_min': 12, 'innata': True},
              doc='generador de la marcha: interneuronas que alternan flexor con extensor y una pierna con la otra')
        if GUIA.get('vsc'):
            for parte, tipo in (('ventral', 'GLU_V'), ('ventral_lenta', 'GLU_VL')):
                G.pob(COPIA + parte, tipo, 1000, 'medula_espinal', grupos=dos, forma='columna', tasa=GUIA.get('vtasa', 20.0), extra={'m_min': int(GUIA.get('vmin', 150))},
                      doc='tracto espinocerebeloso ventral: la copia del ritmo del generador que va al cerebelo')
    if GUIA.get('mus'):
        G.pob(RELEVO_M, 'GLU', 400, 'medulla', grupos=ORDEN, forma='columna', tasa=15.0, extra={'m_min': 10},
              doc='relevo bulbar del sentido muscular (núcleo Z y parte rostral del cuneiforme): una columna por músculo')
        if GUIA.get('mop'):
            G.pob('bul.musculo.{h}.gaba', 'GABA', 200, 'medulla', grupos=ORDEN, forma='columna', tasa=20.0, extra={'m_min': 6},
                  doc='interneuronas del relevo muscular: cada músculo frena el relevo de su contrario')
        G.pob(TALAMO_M, 'TC_M', 400, 'th_vp', grupos=ORDEN, forma='columna', extra={'m_min': 10},
              doc='ventral posterolateral, parte oral: el sentido muscular, aparte del tacto, hacia el área 3a y la 4')
        for h in 'ID':
            G.pobs[f'ent.propio.{h}.cuerpo'].extra['m_min'] = int(GUIA.get('husos', 40))
    elif GUIA.get('husos'):
        for h in 'ID':
            G.pobs[f'ent.propio.{h}.cuerpo'].extra['m_min'] = int(GUIA['husos'])
    if GUIA.get('tacmin'):
        # neuronas mínimas por región de la piel, de la cara y de la mandíbula: con 20 fibras para la mano (al 10 %), repartidas entre miles de
        # granulosas, cada espiga de una sola movía a cientos
        for h in 'ID':
            for pob in (f'ent.tacto.{h}.cuerpo', f'ent.tacto.{h}.cara'):
                G.pobs[pob].extra['m_min'] = int(GUIA['tacmin'])
            G.pobs[f'ent.propio.{h}.mandibula'].n_min = int(GUIA['tacmin'])
    if GUIA.get('gzh'):
        # ENSAYO: las granulosas de los lóbulos del cuerpo, a más tasa que las demás (0,3 Hz): entre ellas tienen que
        # contar, en cada décima de segundo, cómo están los miembros
        for h in 'ID':
            for b in ('ant', 'VIII'):
                G.pobs[f'cbl.{b}.{h}.granulo'].tasa = GUIA['gzh']
    if GUIA.get('tgr'):
        # ENSAYO: cuánto tiempo suma una granulosa lo que le llega.  Con 8 ms solo dispara cuando coinciden tres de sus cuatro
        # fibras: no cuenta cuánto dispara cada una, y la capa entera va a golpes (ocho veces la variación del azar).  Las de
        # verdad suman durante decenas de milisegundos por sus receptores NMDA (Schwartz y cols. 2012)
        for nombre, p in G.pobs.items():
            if nombre.startswith('cbl.') and nombre.endswith('.granulo'):
                p.extra['tau_gr'] = GUIA['tgr']
    if GUIA.get('npm'):
        for h in 'ID':
            G.pobs[f'pon.np.{h}.motor'].n_min = int(GUIA['npm'])        # fibras pontocerebelosas motoras (al 10 % salían 150)
    if GUIA.get('golgi'):
        # ENSAYO: el freno de Golgi como control de ganancia de cada capa de granulosas (simulador._golgi_paso).  Sin él, en
        # cuanto el cuerpo se movía entraban más fibras paralelas, las Purkinje de las microzonas pasaban de 39 a 60-90 Hz
        # y el núcleo se quedaba callado (p111_zonas.py)
        for nombre, p in G.pobs.items():
            if nombre.startswith('cbl.') and nombre.endswith('.granulo'):
                p.extra['golgi'] = GUIA['golgi']
    # neuronas mínimas por músculo («mmin») y en la salida de la corteza motora («etmin»): estudio, apartado 24
    if GUIA.get('mmin'):
        for h in 'ID':
            for pob in (f'sal.medular.{h}.motoneuronas', PREMOTORA.format(h=h), IA.format(h=h)) + ((PREMOTORA_B.format(h=h),) if GUIA.get('prb') else ()):
                G.pobs[pob].extra['m_min'] = int(GUIA['mmin'])
    if GUIA.get('vis'):
        # ENSAYO: la vista y la mirada, con las neuronas que tendrían a escala 1 (como mucho «vis» por población).  Al 10 % cada mitad de la retina son
        # 10 x 6 puntos y el recto lateral lo mueven tres motoneuronas: un disco de 25 grados cambiaba 20 células y los ojos no iban hacia él (p143_ver.py)
        for nombre, p in G.pobs.items():
            if nombre.startswith(('ent.retina.', 'tal.lgn.', 'mes.cs.', 'pon.frpp.', 'pon.omnipausa.', 'sal.ocular.') + (('ent.vestibular.', 'pon.vestibular.') if GUIA.get('ojn') else ())) \
                    or (GUIA.get('mirz') and nombre.endswith('.visaud')):
                if p.grupos:
                    p.extra['m_min'] = int(min(p.n, GUIA['vis']) / len(p.grupos))
                else:
                    p.n_min = int(min(p.n, GUIA['vis']))
                if nombre.startswith('sal.ocular.'):
                    p.tipo, p.homeostasis = 'MOTO_I' if GUIA.get('mint') else 'MOTO_F', 0.0
                if GUIA.get('ojn') and nombre.startswith(('sal.ocular.', 'pon.frpp.')):
                    # «ojn»: cuántas veces más.  El recto lateral lo movían 32 motoneuronas, y su ruido llevaba el ojo 20 grados de un lado a otro
                    if p.grupos:
                        p.extra['m_min'] = int(p.n * GUIA['ojn'] / len(p.grupos))
                    else:
                        p.n_min = int(p.n * GUIA['ojn'])
                if GUIA.get('fijo') and nombre.startswith('pon.frpp.'):
                    # «fijo» (Hz): las neuronas que lanzan las sacadas callan mientras se fija la vista.  Con la media de 2 Hz que les pedía su
                    # homeostasis, disparaban solas y todas a la vez, y los dos ojos saltaban 12 grados a un lado y a otro sin nada que mirar
                    p.tasa, p.homeostasis = GUIA['fijo'], 0.0
                if GUIA.get('csp') and nombre.startswith('mes.cs.') and nombre.endswith('.profundo'):
                    p.tasa, p.homeostasis = GUIA['csp'], 0.0                  # y lo mismo la capa del colículo que las manda
                if GUIA.get('css') and nombre.startswith('mes.cs.') and nombre.endswith('.superficial'):
                    p.tasa, p.homeostasis = GUIA['css'], 0.0
                if nombre.startswith('ent.retina.') and p.grupos:
                    # cuánto responde a que cambie la luz de todo el campo: con 1, cada parpadeo encendía la retina entera y tapaba lo que hay delante
                    p.extra['entero'] = GUIA.get('ente', 0.1)
                    p.extra['activa'] = GUIA.get('reta', 100.0)                # Hz con el mayor contraste (sin esto, 32)
    if GUIA.get('etmin'):
        for h in 'ID':
            G.pobs[f'ctx.m1.{h}.L5_ET'].n_min = int(GUIA['etmin'])


def conexiones(G):
    from .tronco import musculo
    # Tamaño mínimo de la salida simpática: con 2 preganglionares por órgano (lo que sale al 10 %), la respuesta al
    # frío o al calor era ruido de un cerebro a otro.
    if GUIA.get('nsim'):
        for h in 'ID':
            G.pobs[f'sal.auto.{h}.simpatico'].extra['m_min'] = int(GUIA['nsim'])
    for pr in G.proys:
        if pr.origen.startswith('bul.nts.') and pr.origen.endswith('.gustativo') \
                and pr.destino in ('hpt.lh.I.glu', 'hpt.lh.D.glu', 'mes.ppn.I.glu', 'mes.ppn.D.glu'):
            pr.w *= PESO_DULCE
            if pr.w0 is not None:
                pr.w0 *= PESO_DULCE
        if pr.origen.startswith('ent.dolor.') and pr.destino in ('med.asta.I.flexora', 'med.asta.D.flexora'):
            pr.sigma = SIGMA_RETIRADA
        if pr.origen in ('med.asta.I.flexora', 'med.asta.D.flexora') and pr.destino.endswith('.motoneuronas'):
            pr.w *= PESO_RETIRADA
            if pr.w0 is not None:
                pr.w0 *= PESO_RETIRADA
    # la vía trigémino-olivar («trig») y, solo en ensayos, la ganancia de los relevos del oído y del tacto
    AUD_O, AUD_D = ('ent.coclea.', 'pon.coclear.', 'pon.oliva_sup.', 'mes.ci.'), ('pon.coclear.', 'pon.oliva_sup.', 'mes.ci.', 'tal.mgn.')
    SOM_O = ('ent.tacto.', 'bul.gracil.', 'bul.cuneiforme.', 'pon.trigemino.')
    SOM_D = ('bul.gracil.', 'bul.cuneiforme.', 'pon.trigemino.', 'tal.vpl.', 'tal.vpm.')
    TC = {'tal.mgn.': 'ctx.a1.', 'tal.vpl.': 'ctx.s1.', 'tal.vpm.': 'ctx.s1.', 'tal.lgn.': 'ctx.v1.'}
    for pr in G.proys:
        f = None
        if pr.origen.startswith(AUD_O) and pr.destino.startswith(AUD_D) and pr.origen[:8] != pr.destino[:8]:
            f = GUIA.get('aud')
        elif pr.origen.startswith(SOM_O) and pr.destino.startswith(SOM_D):
            f = GUIA.get('som')
        elif pr.origen[:8] in TC and pr.destino.startswith(TC[pr.origen[:8]]):
            f = GUIA.get('tc')
        if f and pr.w is not None:
            pr.w *= f
            if pr.w0 is not None:
                pr.w0 *= f
        if GUIA.get('auds') and pr.origen.startswith(AUD_O[1:]) and pr.destino.startswith(AUD_D[1:]) and pr.origen[:8] != pr.destino[:8]:
            pr.sigma = GUIA['auds']                    # relevos del oído más finos: no mezclar bandas vecinas
    # ENSAYO (causa 7): que lo que el accumbens aprende a esperar frene a la dopamina (Houk, Adams y Barto 1995)
    for pr in G.proys:
        f = None
        if pr.origen.endswith('.dMSN') and pr.destino.endswith('.DA'):
            f = GUIA.get('pdir')
        elif pr.origen.startswith('gb.accumbens.') and pr.origen.endswith('.dMSN') and pr.destino.endswith('vta.I.GABA') or \
                pr.origen.startswith('gb.accumbens.') and pr.origen.endswith('.dMSN') and pr.destino.endswith('vta.D.GABA'):
            f = GUIA.get('pdis')
        if f is not None and pr.w is not None:
            pr.w *= f
            if pr.w0 is not None:
                pr.w0 *= f
        if GUIA.get('tub') and pr.origen.startswith('olf.bulbo.') and pr.destino.startswith('gb.accumbens.'):
            pr.k = GUIA['tub']                         # tubérculo olfatorio: el bulbo llega denso al estriado ventral
            if GUIA.get('teta'):
                pr.eta = 0.02 * GUIA['teta']               # y aprende más deprisa (0,02 es el valor de la regla)
    if GUIA.get('trig'):
        G.con('bul.trigemino.{h}.espinal', 'bul.oliva.{c}.IO', 3, regla='fija', sigma=1.0, w=GUIA['trig'], via='trigémino-olivar (cruzada)')
        G.con('pon.trigemino.{h}.principal', 'bul.oliva.{c}.IO', 2, regla='fija', sigma=1.0, w=GUIA['trig'], via='trigémino-olivar (cruzada)')
    # la corteza motora deja la vía directa y llega a la capa premotora con dos mapas (flexores, extensores)
    G.proys = [pr for pr in G.proys if not (pr.origen.startswith('ctx.m1.') and pr.origen.endswith('.L5_ET')
                                            and pr.destino.endswith('.motoneuronas'))]
    F = dict(regla='fija')
    cstk = float(GUIA.get('cstk', 12))             # sinapsis corticoespinales por premotora
    for lado, k in (('{c}', cstk * 0.88), ('{h}', cstk * 0.12)):
        o = 'ctx.m1.' + lado + '.L5_ET'
        G.con(o, PREMOTORA, k, o=(0.0, 0.35), d=(0.0, 0.5), sigma=0.03, w=0.10,
              via='cst sobre las premotoras de los flexores', **F)
        G.con(o, PREMOTORA, k, o=(0.35, 0.7), d=(0.5, 1.0), sigma=0.03, w=0.10,
              via='cst sobre las premotoras de los extensores', **F)
    G.con('mes.rojo.{c}.magno', PREMOTORA, 4, d=(7 / 20.0, 10 / 20.0), sigma=1.0, w=0.10, via='rubroespinal (cruzado)', **F)
    if GUIA.get('vis'):
        # El reflejo de mirar.  En el genoma todo el mapa del colículo empujaba igual a los ojos, y mandaba girar el cuello con el esternocleidomastoideo
        # del otro lado, que lo gira hacia donde no es.  Aquí empuja más lo que está más lejos del centro («mirs», peso), y gira el del mismo lado
        G.proys = [pr for pr in G.proys if pr.via != 'tectorreticular (cruzada): sacadas' and not (pr.origen.startswith('mes.cs.') and pr.destino.startswith('sal.cuello.'))]
        for k, a in ((2, 0.0), (8, 0.25), (16, 0.5), (26, 0.75)):
            G.con('mes.cs.{h}.profundo', 'pon.frpp.{c}.exc', k, o=(a, a + 0.25), sigma=1.0, w=GUIA.get('mirs', 0.2), via='tectorreticular (cruzada): sacadas, por excentricidad', **F)
        G.con('mes.cs.{h}.profundo', 'sal.cuello.{h}.XI', 4, sigma=1.0, w=0.08, via='tectoespinal: gira la cabeza hacia lo que ve', **F)
        if GUIA.get('mirz'):
            # Dónde está lo que ve, para el cerebelo que gira y levanta la cabeza: del colículo, punto por punto, a los núcleos del puente, y de ahí al
            # vermis posterior, que es el de la mirada.  «mirz»: cuántas de sus 2000 fibras paralelas le llegan de ahí a cada Purkinje del cuello
            G.proys = [pr for pr in G.proys if pr.via != 'tectopontina']
            G.con('mes.cs.{h}.profundo', 'pon.np.{h}.visaud', 12, sigma=0.05, w=GUIA.get('mirp', 0.2), via='tectopontina: en su sitio del mapa', **F)
            for pr in G.proys:
                if pr.destino.startswith('cbl.verm_post.') and pr.destino.endswith('.granulo') and pr.origen.endswith('.visaud'):
                    pr.sigma = 0.08
    if GUIA.get('resp'):
        # Respirar según el esfuerzo.  Al frénico solo le llegaba el compás del centro respiratorio: una espiga por respiración, pidiera lo que
        # pidiera, y su homeostasis borraba lo demás en medio minuto.  Con las piernas tensas el cuerpo gastaba cuatro veces lo que en reposo, seguía
        # respirando como en reposo y al minuto le quedaba a cada músculo la quinta parte de su fuerza (p144_respirar.py).  Ahora le llegan también,
        # por las neuronas premotoras del grupo respiratorio ventral (en una proyección), cuánto CO2 hay y cuánto se mueve el cuerpo:
        #   resp, respk  peso y sinapsis de las premotoras de la médula: resumen el mando central y los receptores de los músculos que trabajan
        #   quim         peso de los quimiorreceptores centrales;  comp  peso del compás del centro respiratorio
        G.con('ent.humoral.M.sensores', 'sal.respiracion.{h}.frenico', 8, o=(7 / 8.0, 1.0), sigma=1.0, w=GUIA.get('quim', 0.1), via='quimiorreceptores centrales: cuánto respirar', **F)
        for lado in ('{h}', '{c}'):
            G.con(PREMOTORA, 'sal.respiracion.' + lado + '.frenico', int(GUIA.get('respk', 5)), sigma=1.0, w=GUIA['resp'], via='el esfuerzo empuja la respiración', **F)
        for pr in G.proys:
            if pr.via == 'bulboespinal respiratoria':
                pr.w = GUIA.get('comp', 0.01)
    # dentro de la capa: recurrencia del grupo, y freno del antagonista por las Ia
    G.con(PREMOTORA, PREMOTORA, 6, sigma=0.012, w=0.10, via='recurrencia del grupo', **F)
    G.con(PREMOTORA, IA, 6, sigma=0.012, w=0.15, via='local', **F)
    G.con(IA, PREMOTORA, 6, o=(0.0, 0.5), d=(0.5, 1.0), sigma=0.012, w=0.20, via='inhibición recíproca (medio centro)', **F)
    G.con(IA, PREMOTORA, 6, o=(0.5, 1.0), d=(0.0, 0.5), sigma=0.012, w=0.20, via='inhibición recíproca (medio centro)', **F)
    if GUIA.get('paso'):
        # Generador de la marcha (estudio, apartado 24): el recién nacido da pasos automáticos (Ivanenko, Dominici y cols.
        # 2013).  Los medios centros se frenan entre sí; los del mismo tipo de las dos piernas, por las comisurales
        # (Kiehn 2016); que aquí sean inhibidoras es una elección del modelo.  Igual y flojo para los tres músculos de cada lado: afinarlo es cosa de la corteza.
        mitad = ((0.0, 0.5), (0.5, 1.0))
        for q in (0, 1):
            G.con(CENTRO, CENTRO, 8, o=mitad[q], d=mitad[q], sigma=1.0, w=0.24, w0=0.24, via='recurrencia del medio centro', **F)
            G.con(CENTRO, FRENO, 11, o=mitad[q], d=mitad[q], sigma=1.0, w=0.25, w0=0.25, via='local', **F)
            G.con(FRENO, CENTRO, 6, o=mitad[q], d=mitad[1 - q], sigma=1.0, w=0.15, via='alternancia de flexor y extensor', **F)
            G.con(FRENO, 'med.marcha.{c}.centro', 6, o=mitad[q], d=mitad[q], sigma=1.0, w=0.10, via='comisural: alternancia de las piernas', **F)
            for seg in ('cadera', 'rodilla', 'tobillo'):
                j = ORDEN.index(seg + ('_extensor' if q else '_flexor'))
                G.con(CENTRO, PREMOTORA, 6, o=mitad[q], d=(j / 20.0, (j + 1) / 20.0), sigma=1.0, w=GUIA['paso'], via='generador de la marcha', **F)
        if GUIA.get('vsc'):
            for q in (0, 1):
                for parte in ('ventral', 'ventral_lenta'):
                    G.con(CENTRO, COPIA + parte, 12, o=mitad[q], d=mitad[q], sigma=1.0, w=0.12, via='copia del generador', **F)
        # lo pone en marcha la región locomotora del mesencéfalo, por la reticular, y la planta del pie al apoyar
        G.con('bul.frb.{h}.glu', CENTRO, 4, sigma=1.0, w=GUIA.get('pimp', 0.10), via='reticuloespinal: orden de andar', **F)
        G.con('ent.tacto.{h}.cuerpo', CENTRO, 6, o=(0.0, 0.2), sigma=1.0, w=GUIA.get('pimp', 0.10), via='planta del pie: apoyo', **F)
        if GUIA.get('pcad'):
            # ENSAYO: la cadera pone el generador en hora.  La cadera extendida (huso del flexor) empieza el paso; la flexionada
            # (huso del extensor), el apoyo (Pang y Yang 2000, en niños de 5 a 12 meses)
            for q, seg_ext in ((0, False), (1, True)):
                G.con('ent.propio.{h}.cuerpo', CENTRO, 8, o=musculo('cadera', seg_ext), d=mitad[q], sigma=1.0, w=GUIA['pcad'], w0=GUIA['pcad'], via='husos de la cadera', **F)
    if GUIA.get('mus'):
        # El sentido muscular con vía propia (estudio, apartado 24).  En el genoma de siempre los husos comparten relevo con el
        # tacto y los del flexor y el extensor, de signo contrario, se juntan: a la corteza no llegaba en qué momento está
        # el miembro.  Los husos van por su relevo del bulbo a la parte oral del ventral posterolateral y de ahí al área 3a
        # (en la base de conocimiento: propiocepción muscular) y a la corteza motora, al músculo que se estira
        for j, nom in enumerate(ORDEN):
            seg, _, tipo = nom.rpartition('_')
            ext = tipo == 'extensor'
            oj, jm = (j / 20.0, (j + 1) / 20.0), j % 10
            s1 = (jm * 0.07 + (0.035 if ext else 0.0), jm * 0.07 + (0.07 if ext else 0.035))
            m1 = ((0.35 if ext else 0.0) + jm * 0.035, (0.35 if ext else 0.0) + (jm + 1) * 0.035)
            G.con('ent.propio.{h}.cuerpo', RELEVO_M, 8, o=musculo(seg, ext), d=oj, sigma=1.0, w=0.30, w0=0.30, via='husos: cordón posterior y espinomedular', **F)
            if GUIA.get('mop'):
                op = ORDEN.index(seg + ('_flexor' if ext else '_extensor'))
                G.con('ent.propio.{h}.cuerpo', 'bul.musculo.{h}.gaba', 8, o=musculo(seg, ext), d=oj, sigma=1.0, w=0.30, w0=0.30, via='husos: cordón posterior', **F)
                G.con('bul.musculo.{h}.gaba', RELEVO_M, 5, o=oj, d=(op / 20.0, (op + 1) / 20.0), sigma=1.0, w=GUIA['mop'], w0=GUIA['mop'], via='freno entre músculos contrarios', **F)
            G.con(RELEVO_M, 'tal.vpl.{c}.musculo', 8, o=oj, d=oj, sigma=1.0, w=0.40, w0=0.40, via='lemnisco medial (cruza en el bulbo)', **F)
            for capa, k in (('L4', 12), ('L23_IT', 4)):
                G.con(TALAMO_M, 'ctx.s1.{h}.' + capa, k, o=oj, d=s1, sigma=1.0, w=GUIA['mus'], w0=GUIA['mus'], via='tálamo-cortical: área 3a', **F)
            for capa, k in (('L23_IT', 8), ('L5_ET', 8)):
                G.con(TALAMO_M, 'ctx.m1.{h}.' + capa, k, o=oj, d=m1, sigma=1.0, w=GUIA['mus'], w0=GUIA['mus'],
                      via=f'{MAPA_M}{nom}>{nom}' if capa == 'L5_ET' and GUIA.get('msin') else 'tálamo-cortical: área 4', **F)
        if GUIA.get('msin'):
            # cada músculo de un miembro siente también a los demás del mismo miembro: es lo que hace falta para que la
            # corteza mande según el momento del paso (p101_sentido.py).  Nacen flojas; cuánto pesa cada una se aprende
            for miembro in (('tobillo', 'rodilla', 'cadera'), ('hombro', 'codo', 'muneca')):
                musc = [f'{x}_{t}' for x in miembro for t in ('flexor', 'extensor')]
                for a in musc:
                    for b in musc:
                        if a == b:
                            continue
                        j, k = ORDEN.index(a), ORDEN.index(b)
                        G.con(TALAMO_M, 'ctx.m1.{h}.L5_ET', 5, o=(j / 20.0, (j + 1) / 20.0), d=(k * 0.035, (k + 1) * 0.035), sigma=1.0,
                              w=GUIA['msin'], w0=GUIA['msin'], via=f'{MAPA_M}{a}>{b}', **F)
        G.con('tal.trn.{h}.TRN', TALAMO_M, 6, o=(0.2, 0.295), sigma=1.0, regla='inh', w=0.10, via='retículo-talámica')
    mot = 'sal.medular.{h}.motoneuronas'
    for j, nom in enumerate(ORDEN):
        seg, _, tipo = nom.rpartition('_')
        ext = tipo == 'extensor'
        oj = (j / 20.0, (j + 1) / 20.0)
        # «bsal», «brec»: en el cuello y el brazo, cuánto más pesa la microzona sobre las premotoras, y la recurrencia del grupo
        # (peso final; «breck» sinapsis).  Un grupo que se sostiene a sí mismo da 2,7 veces más fuerza a una orden sostenida y un tercio
        # menos de temblor en reposo; a cambio responde más despacio, y por eso no se pone en las piernas (p119_cadena.py)
        # «tsal»: lo mismo en el tronco.  Con el peso de las piernas, la microzona del tronco al máximo no pasaba de un 10 % de la
        # fuerza (p130_tensar.py), y para sentarse erguido hace falta bastante más.  «psal»: en las piernas (p138_techo.py)
        bs = GUIA.get('bsal', 1.0) if seg in BRAZO else GUIA.get('tsal' if seg == 'tronco' else 'psal', 1.0)
        if GUIA.get('brec') and seg in BRAZO:
            G.con(PREMOTORA, PREMOTORA, GUIA.get('breck', 12), o=oj, d=oj, sigma=1.0, w=GUIA['brec'], via=VIA_BRAZO, **F)
        # «brz»: cuánto más manda la médula en los brazos que en las piernas.  De pie, el brazo cuelga y hay que levantarlo; con
        # la misma ganancia, la microzona del codo se ponía al máximo y la mano no llegaba a la boca (p121_posturas.py)
        fb = GUIA.get('brz', 1.0) if seg in ('hombro', 'codo', 'muneca', 'dedos_mano') else 1.0
        G.con(PREMOTORA, mot, int(GUIA.get('pmk', 10)), o=oj, d=musculo(seg, ext), sigma=1.0, w=0.25 * fb, via='premotora -> su músculo', **F)
        G.con(IA, mot, 6, o=oj, d=musculo(seg, not ext), sigma=1.0, w=0.20, via='inhibición recíproca', **F)
        # «miop»: el mismo reflejo en la cadera, la rodilla y el tobillo.  Con 0.4 no cambia nada de pie, y con 0.8 estorba, porque también
        # tensa los flexores (p138_techo.py): lo que faltaba era fuerza, «psal»
        mio = GUIA.get('mio' if seg in POSTURA else 'miop' if seg in ('cadera', 'rodilla', 'tobillo') else '')
        if GUIA.get('mio') and mio:
            G.con(HUSO, mot, int(GUIA.get('miok', 10)), o=musculo(seg, ext), d=musculo(seg, ext), sigma=1.0, w=mio, via='reflejo de estiramiento: el músculo que se estira', **F)
        # «pren»: el reflejo de prensión del recién nacido.  Lo que toca la palma cierra los dedos, por interneuronas de la médula
        # (Futagi y cols. 2012).  Sin él la mano solo podía estar siempre abierta o siempre cerrada: cerrada no le cabe nada
        if GUIA.get('pren') and seg == 'dedos_mano' and not ext:
            for d in (PREMOTORA, IA):
                G.con('ent.tacto.{h}.cuerpo', d, int(GUIA.get('prenk', 10)), o=(0.8, 1.0), d=oj, sigma=1.0, w=GUIA['pren'], via='reflejo de prensión: el tacto de la mano', **F)
        if GUIA.get('ib'):
            # la carga del antagonista: excita a las premotoras de este músculo y a sus Ia, que frenan al cargado
            ant = musculo(seg, not ext)
            G.con(TENDON, PREMOTORA, 6, o=ant, d=oj, sigma=1.0, w=GUIA['ib'], via='Ib: excita al antagonista del músculo cargado', **F)
            G.con(TENDON, IA, 6, o=ant, d=oj, sigma=1.0, w=GUIA['ib'], via='Ib: inhibición autógena del músculo cargado', **F)
        if GUIA.get('zonas'):
            ant = musculo(seg, not ext)
            G.con(TENDON, 'bul.oliva.{c}.zonas', 4, o=ant, d=oj, sigma=1.0, w=GUIA.get('err', 0.15),
                  via='espino-olivar (cruzada): el error que la microzona corrige', **F)
            G.con('bul.oliva.{c}.zonas', PURK_Z, 1, canal='trepadora', o=oj, d=oj, sigma=1.0, w=GUIA.get('cfw', 0.6), unico=True,
                  sobre=0.6, vigor=0.6, via='fibra trepadora de la microzona (cruzada)', **F)
            if GUIA.get('signo'):
                op = ORDEN.index(seg + ('_flexor' if ext else '_extensor'))
                G.con('bul.oliva.{c}.zonas', PURK_Z, 1, canal='contraria', o=(op / 20.0, (op + 1) / 20.0), d=oj, sigma=1.0, w=1.0, unico=True,
                      sobre=0.6, vigor=0.6, via='trepadora del músculo contrario, por las interneuronas moleculares', **F)
            G.con('bul.oliva.{c}.zonas', NUC_Z, 3, o=oj, d=oj, sigma=1.0, w=GUIA.get('col', 0.05),
                  via='colaterales trepadoras de la microzona', **F)
            for canal, w in _corticonuclear():
                G.con(PURK_Z, NUC_Z, 20, canal=canal, o=oj, d=oj, sigma=1.0, w=w, via='corticonuclear de la microzona', **F)
            G.con(NUC_Z, ROJO_Z, 10, o=oj, d=oj, sigma=1.0, w=GUIA.get('nr', 0.30), via='interpósito-rúbrica (cruzada)', **F)
            # «salk»: sinapsis rubroespinales por neurona (muchas y pequeñas en vez de pocas y grandes);
            # «salia»: peso sobre las Ia (por omisión el mismo que sobre las premotoras)
            if GUIA.get('sal', 0.30) > 0:
                G.con(ROJO_Z, PREMOTORA, GUIA.get('salk', 8), o=oj, d=oj, sigma=1.0, w=GUIA.get('sal', 0.30) * bs,
                      via='rubroespinal (cruzado): la microzona sobre su músculo', **F)
            if GUIA.get('salia', GUIA.get('sal', 0.30)) > 0:
                G.con(ROJO_Z, IA, GUIA.get('salk', 8), o=oj, d=oj, sigma=1.0, w=GUIA.get('salia', GUIA.get('sal', 0.30)),
                      via='rubroespinal (cruzado): frena al antagonista por las interneuronas Ia', **F)
            if GUIA.get('vlm'):
                # la salida de la microzona llega también a la corteza que manda ese músculo (interpósito ->
                # tálamo ventrolateral -> M1, aquí en una sola proyección): la corteza sabe lo que el cerebelo mueve
                e0 = 0.35 if ext else 0.0
                jm = j % 10
                G.con(NUC_Z, 'ctx.m1.{c}.L5_ET', int(GUIA.get('vlk', 4)), o=oj, d=(e0 + jm * 0.035, e0 + (jm + 1) * 0.035), sigma=1.0, w=GUIA['vlm'],
                      via='interpósito-tálamo-cortical (cruzada), resumida', **F)
    if GUIA.get('zonas'):
        # las fibras paralelas traen el contexto: el cuerpo y la orden (lóbulo anterior y VIII), y lo que la corteza
        # ve, oye y se propone (VI y Crus I)
        # «pfl»: cuántas de las 600 de VI y Crus I se quedan (las demás pasan a los lóbulos del cuerpo).  Una Purkinje solo recibe
        # las de su laminilla, así que a las del lóbulo anterior no les llegan; y esas capas disparan a golpes (15 y 32 veces la
        # variación del azar; la del lóbulo anterior, 6): sin ellas, el mismo cerebro recién enseñado andaba 21 m/min en vez de 5
        # (p120_ruido.py)
        lat = GUIA.get('pfl', 1.0)
        # «sep»: cada parte del cuerpo con su mapa.  Las microzonas de las piernas y el tronco reciben las fibras paralelas del lóbulo
        # anterior y las del cuello y el brazo, las del VIII, que entonces no lleva la copia del generador de pasos sino el
        # sentido del brazo y el tacto de la mano.  En el cerebelo hay dos mapas del cuerpo, uno en cada lóbulo, con la pierna y el brazo
        # aparte; quedarse aquí con uno para cada miembro es una elección del modelo.  Con todo mezclado, el ritmo de andar
        # tapaba lo que siente la mano y el brazo aprendía una postura media, la misma en todas las fases (p121_posturas.py)
        if GUIA.get('sep'):
            reparto = [('ant', 2000, ((0.0, 0.25), (0.5, 0.75)), (0.0, 0.5)), ('VIII', 2000, ((0.25, 0.5), (0.75, 1.0)), (0.5, 1.0))]
            # «pft»: las del tronco y las del cuello, cada una en su proyección, para que la memoria pueda tratarlas de otra manera que a
            # las de las piernas y los brazos (Cerebro.activar_memoria, postura_cb).  Las mismas sinapsis, repartidas en más grupos
            if GUIA.get('pft'):
                corte = {(0.0, 0.25): 0.2, (0.5, 0.75): 0.7, (0.25, 0.5): 0.3, (0.75, 1.0): 0.8}
                reparto = [(b_, k_, tuple(x for a, b in tramos for x in ((a, corte[a, b]), (corte[a, b], b))), dm) for b_, k_, tramos, dm in reparto]
        else:
            reparto = [(b_, k_, ((0.0, 1.0),), (0.0, 1.0)) for b_, k_ in (('ant', 1000 + 430 * (1.0 - lat)), ('VIII', 400 + 170 * (1.0 - lat)), ('VI', 300 * lat), ('crusI', 300 * lat))]
        for bloque, k, tramos, dm in reparto:
            for d in tramos:
                G.con(f'cbl.{bloque}.' + '{h}.granulo', PURK_Z, k, d=d, regla='cerebelo_signo' if GUIA.get('signo') else 'cerebelo', w=GUIA.get('pfw', 0.03),
                      eta=GUIA.get('pfeta', 0.02), sigma=1.0, sobre=0.0, vigor=0.5, hebb=False, via='fibras paralelas',
                      plazo=int(GUIA['plz']) if GUIA.get('plz') else None)
                if GUIA.get('mli') and GUIA.get('sep'):
                    G.con(MLI_Z, PURK_Z, GUIA.get('mlk', 200), o=dm, d=d, sigma=1.0, w=GUIA['mli'], via='células estrelladas y en cesta', **F)
            if GUIA.get('mli'):
                G.con(f'cbl.{bloque}.' + '{h}.granulo', MLI_Z, k * GUIA.get('mlg', 500) / 2000.0, d=dm, w=GUIA.get('mlp', 0.06), sigma=1.0, via='fibras paralelas', **F)
        if GUIA.get('mli') and not GUIA.get('sep'):
            G.con(MLI_Z, PURK_Z, GUIA.get('mlk', 200), sigma=1.0, w=GUIA['mli'], via='células estrelladas y en cesta', **F)
        G.con('pon.np.{c}.motor', NUC_Z, 8, sigma=1.0, w=0.05, via='colaterales musgosas', **F)
        G.con('ent.propio.{h}.cuerpo', NUC_Z, 4, sigma=1.0, w=0.05, via='colaterales musgosas', **F)
    if GUIA.get('cabz'):
        sal = GUIA.get('sal', 0.30)
        for j, nom in enumerate(CABEZA):
            oj, op = (j / 4.0, (j + 1) / 4.0), ((j ^ 1) / 4.0, ((j ^ 1) + 1) / 4.0)
            G.con(TENDON_C, 'bul.oliva.{c}.cabeza', 4, o=op, d=oj, sigma=1.0, w=GUIA.get('err', 0.15), via='trigémino-olivar y espino-olivar (cruzadas): el error que la microzona corrige', **F)
            for canal, o, w in (('trepadora', oj, GUIA.get('cfw', 0.6)),) + ((('contraria', op, 1.0),) if GUIA.get('signo') else ()):
                G.con('bul.oliva.{c}.cabeza', PURK_C, 1, canal=canal, o=o, d=oj, sigma=1.0, w=w, unico=True, sobre=0.6, vigor=0.6,
                      via='fibra trepadora de la microzona (cruzada)' if canal == 'trepadora' else 'trepadora del músculo contrario, por las interneuronas moleculares', **F)
            G.con('bul.oliva.{c}.cabeza', NUC_C, 3, o=oj, d=oj, sigma=1.0, w=GUIA.get('col', 0.05), via='colaterales trepadoras de la microzona', **F)
            for canal, w in _corticonuclear():
                G.con(PURK_C, NUC_C, 20, canal=canal, o=oj, d=oj, sigma=1.0, w=w, via='corticonuclear de la microzona', **F)
            G.con(NUC_C, 'pon.reticular.{c}.cabeza', 10, o=oj, d=oj, sigma=1.0, w=GUIA.get('nr', 0.30), via='cerebelorreticular (cruzada)', **F)
            G.con('pon.reticular.{c}.cabeza', PREM_C, GUIA.get('salk', 8), o=oj, d=oj, sigma=1.0, w=sal * GUIA.get('bsal', 1.0), via='reticulobulbar (cruzada)', **F)
            G.con('pon.reticular.{c}.cabeza', FRENO_C, GUIA.get('salk', 8), o=oj, d=oj, sigma=1.0, w=GUIA.get('salia', sal), via='reticulobulbar (cruzada)', **F)
            if GUIA.get('brec'):
                G.con(PREM_C, PREM_C, GUIA.get('breck', 12), o=oj, d=oj, sigma=1.0, w=GUIA['brec'], via=VIA_BRAZO, **F)
            G.con(PREM_C, FRENO_C, 6, o=oj, d=oj, sigma=1.0, w=0.15, via='local', **F)
            G.con(FRENO_C, PREM_C, 6, o=oj, d=op, sigma=1.0, w=0.20, via='inhibición del contrario', **F)
            G.con(PREM_C, DIANA_C[j][0], int(GUIA.get('pmk', 10)), o=oj, d=DIANA_C[j][1], sigma=1.0, w=0.25, via='premotora -> su músculo', **F)
            G.con(FRENO_C, DIANA_C[j ^ 1][0], 6, o=oj, d=DIANA_C[j ^ 1][1], sigma=1.0, w=0.20, via='inhibición del contrario', **F)
        lat = GUIA.get('pfl', 1.0)
        for bloque, k in (('VIII', 2000),) if GUIA.get('sep') else (('ant', 1000 + 430 * (1.0 - lat)), ('VIII', 400 + 170 * (1.0 - lat)), ('VI', 300 * lat), ('crusI', 300 * lat)):
            G.con(f'cbl.{bloque}.' + '{h}.granulo', PURK_C, k, regla='cerebelo_signo' if GUIA.get('signo') else 'cerebelo', w=GUIA.get('pfw', 0.03),
                  eta=GUIA.get('pfeta', 0.02), sigma=1.0, sobre=0.0, vigor=0.5, hebb=False, via='fibras paralelas', plazo=int(GUIA['plz']) if GUIA.get('plz') else None)
        if GUIA.get('mli'):
            G.con(MLI_Z, PURK_C, GUIA.get('mlk', 200), o=(0.5, 1.0) if GUIA.get('sep') else (0.0, 1.0), sigma=1.0, w=GUIA['mli'], via='células estrelladas y en cesta', **F)
        G.con('pon.np.{c}.motor', NUC_C, 8, sigma=1.0, w=0.05, via='colaterales musgosas', **F)
        G.con('ent.propio.{h}.cuerpo', NUC_C, 4, sigma=1.0, w=0.05, via='colaterales musgosas', **F)
    if GUIA.get('vis') and GUIA.get('mirz'):
        # las Purkinje que levantan y giran la cabeza cambian «mirz» de sus 2000 fibras del lóbulo VIII por otras del vermis posterior, que traen dónde está
        # lo que ve.  Cada lado del cerebelo sabe de lo que hay en el suyo
        suyas = []
        for pr in G.proys:
            if pr.via == 'fibras paralelas' and '.VIII.' in pr.origen:
                h, giro = pr.origen.split('.')[2], (0.5, 1.0)
                if pr.destino == PURK_C.format(h=h) and pr.d == (0.0, 1.0):
                    suyas += [dataclasses.replace(pr, d=(0.0, 0.5)), dataclasses.replace(pr, d=giro, k=pr.k - GUIA['mirz']),
                              dataclasses.replace(pr, d=giro, k=GUIA['mirz'], origen=f'cbl.verm_post.{h}.granulo')]
                    continue
                if pr.destino == PURK_Z.format(h=h) and pr.d in ((0.25, 0.3), (0.75, 0.8)):
                    suyas += [dataclasses.replace(pr, k=pr.k - GUIA['mirz']), dataclasses.replace(pr, k=GUIA['mirz'], origen=f'cbl.verm_post.{h}.granulo')]
                    continue
            suyas.append(pr)
        G.proys = suyas
    if GUIA.get('gesp'):
        # ENSAYO: en los lóbulos del cuerpo (anterior y VIII), más dendritas de cada granulosa para el sentido muscular
        # (espinocerebelosa) y menos para la corteza motora.  Cada una tiene cuatro
        for pr in G.proys:
            if pr.destino.split('.')[1] in ('ant', 'VIII') and pr.destino.endswith('.granulo'):
                if pr.origen.startswith('ent.propio.'):
                    pr.k = GUIA['gesp']
                elif pr.origen.startswith('pon.np.'):
                    pr.k = max(0.25, 3.75 - GUIA['gesp'])
                elif pr.origen.startswith('bul.lrn.'):
                    pr.k = 0.25
    if GUIA.get('paso') and GUIA.get('pcop'):
        # ENSAYO: la copia del generador de pasos al cerebelo (tracto espinocerebeloso ventral: Arshavsky y cols. 1978, que
        # disparan con el ritmo también sin movimiento).  «pcop»: cuántas de las cuatro dendritas de cada granulosa la reciben.
        # Sin ella, el cuerpo suelto se salía del ciclo del paso y ya no volvía (p112_banco.py)
        for b in ('ant',) if GUIA.get('sep') else ('ant', 'VIII'):
            for pr in G.proys:
                if pr.destino in (f'cbl.{b}.I.granulo', f'cbl.{b}.D.granulo') and pr.canal != 'inh' and '.golgi' not in pr.origen:
                    pr.k *= (4.0 - GUIA['pcop']) / 4.0
            # sus neuronas disparan en ráfagas, a 90 Hz de media (las demás fibras musgosas, a 5-17): con el peso de las otras
            # («pcw» 0,42) la capa entera iba detrás del generador.  Y son pocas y van juntas: por un relevo de cientos de
            # neuronas («vsc»), la copia llega repartida
            # «ubc»: con la copia tal cual, las fibras paralelas distinguen una mitad del paso de la otra, pero no el principio de
            # cada mitad de su final, y las rodillas, que van un cuarto de ciclo por delante de las caderas, aprendían a
            # destiempo (p118_codigo.py).  Las células en penacho de la capa granulosa devuelven más tarde lo que les llega, cada
            # una a su tiempo (Guo y cols. 2021); en el pez eléctrico son las que reparten en el tiempo la copia de la orden
            # motora (Kennedy y cols. 2014).  Aquí, resumidas: la misma copia con cuatro retrasos, el mayor de «ubc» ms
            retrasos = [None] + [int(GUIA['ubc'] * i / 3.0) for i in (1, 2, 3)] if GUIA.get('ubc') else [None]
            for o, kk in ((COPIA + 'ventral', 0.5), (COPIA + 'ventral_lenta', 0.5)) if GUIA.get('vsc') else ((CENTRO, 1.0),):
                for ret in retrasos:
                    G.con(o, f'cbl.{b}.' + '{h}.granulo', kk * GUIA['pcop'] / len(retrasos), w=GUIA.get('pcw', 0.08), sigma=1.0, sobre=0.0, vigor=0.5, hebb=False,
                          via='fibras musgosas: espinocerebelosa ventral (copia del generador)' + (f', por células en penacho, {ret} ms' if ret else ''), retardo=ret, **F)
    if GUIA.get('sep'):
        # las cuatro dendritas de cada granulosa del lóbulo VIII: sentido muscular del cuello y del brazo («vpro»), tacto del brazo y de la
        # mano («vtac»), cara y mandíbula («vcar») y, lo que queda, la corteza motora.  Una parte («vret») llega con uno, dos o tres
        # tercios de «vubc» ms de retraso, por las células en penacho: lo que pasaba hace un momento
        G.proys = [pr for pr in G.proys if not (pr.destino in ('cbl.VIII.I.granulo', 'cbl.VIII.D.granulo') and pr.canal != 'inh' and '.golgi' not in pr.origen)]
        vp, vt, vc, vr = GUIA.get('vpro', 1.3), GUIA.get('vtac', 1.2), GUIA.get('vcar', 0.5), GUIA.get('vret', 0.5)
        for o, tr, k in (('ent.propio.{h}.cuerpo', (0.5, 1.0), vp), ('ent.tacto.{h}.cuerpo', (0.6, 1.0), vt), ('ent.tacto.{h}.cara', (0.0, 1.0), vc / 2),
                         ('ent.propio.{h}.mandibula', (0.0, 1.0), vc / 2), ('pon.np.{c}.motor', (0.0, 1.0), max(0.0, 4.0 - vp - vt - vc))):
            tarde = 0.0 if o.startswith('pon.') else vr
            for ret, f in [(None, 1.0 - tarde)] + [(int(GUIA.get('vubc', 450) * i / 3.0), tarde / 3.0) for i in (1, 2, 3)]:
                G.con(o, 'cbl.VIII.{h}.granulo', k * f, o=tr, w=GUIA.get('vw', 0.42), sigma=1.0, sobre=0.0, vigor=0.5, hebb=False, retardo=ret,
                      via='fibras musgosas del brazo y de la cabeza' + (f', por células en penacho, {ret} ms' if ret else ''), **F)
    if GUIA.get('tac'):
        # ENSAYO: el tacto del cuerpo como fibra musgosa de los lóbulos del cuerpo (parte cutánea de las vías cuneo y espinocerebelosas).
        # Qué hay en la mano, y si el pie apoya, no se sabe por la postura: sin él, llevarse la mano a la boca con comida o sin ella
        # era el mismo contexto.  «tac»: cuántas de las cuatro dendritas; las demás ceden en proporción
        for b in ('ant', 'VIII'):
            for pr in G.proys:
                if pr.destino in (f'cbl.{b}.I.granulo', f'cbl.{b}.D.granulo') and pr.canal != 'inh' and '.golgi' not in pr.origen:
                    pr.k *= (4.0 - GUIA['tac']) / 4.0
            G.con('ent.tacto.{h}.cuerpo', f'cbl.{b}.' + '{h}.granulo', GUIA['tac'], w=GUIA.get('tacw', 0.42), sigma=GUIA.get('tacs', 0.3), sobre=0.0, vigor=0.5, hebb=False,
                  via='fibras musgosas: tacto (cuneocerebelosa y espinocerebelosa dorsal)', **F)
    if GUIA.get('ubm'):
        # ENSAYO: lo mismo para una parte («ubm») de las demás fibras musgosas de los lóbulos del cuerpo: dónde estaban los
        # miembros, y qué se les mandó, hace una y dos décimas
        for pr in list(G.proys):
            if pr.destino.split('.')[1] in ('ant', 'VIII') and pr.destino.endswith('.granulo') and pr.canal != 'inh' \
                    and '.golgi' not in pr.origen and not pr.origen.startswith('med.'):
                for ret in (100, 200):
                    G.proys.append(dataclasses.replace(pr, k=pr.k * GUIA['ubm'] / 2.0, retardo=ret, via=(pr.via or '') + f', por células en penacho, {ret} ms'))
                pr.k *= 1.0 - GUIA['ubm']
    if GUIA.get('prb'):
        _separa_brazo(G)
    # ENSAYO («pesc», «mesc»): con la homeostasis intrínseca nadie baja ya las entradas de las premotoras y de las
    # motoneuronas; estos factores ponen su tamaño (el escalado del desarrollo las dejaba en 0,12 y 0,27)
    for pr in G.proys:
        f = GUIA.get('pescb', 0.12) if GUIA.get('prb') and pr.destino.startswith(('med.premotora.', 'bul.premotora.')) and pr.destino.endswith(('.brazo', '.cabeza')) else \
            GUIA.get('pesc') if pr.destino.startswith('med.premotora.') or pr.destino.endswith('.cabeza') and pr.destino.startswith('bul.premotora.') else \
            GUIA.get('mesc') if pr.destino.startswith('sal.medular.') and pr.destino.endswith('.motoneuronas') \
            or GUIA.get('cabz') and pr.destino.startswith(('sal.masticacion.', 'sal.cuello.')) else None
        if pr.via == VIA_BRAZO:
            f = None
        elif pr.origen.startswith('med.ia.') or pr.origen.endswith('.freno_cabeza'):
            f = GUIA.get('iam')                        # la inhibición recíproca, a la medida de las entradas
        elif pr.origen.endswith('.inhibidora'):
            f = None
        elif f and pr.origen.startswith('ctx.m1.'):
            f *= GUIA.get('cstw', 1.0)                 # la vía corticoespinal del recién nacido, aún floja
        elif f and pr.origen.startswith('med.premotora.') and pr.destino.startswith('med.premotora.'):
            f *= GUIA.get('rec', 1.0)                  # recurrencia dentro de cada grupo premotor
        if f is not None and f != 1.0:
            pr.w *= f
            if pr.w0 is not None:
                pr.w0 *= f
