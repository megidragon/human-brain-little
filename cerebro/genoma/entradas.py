# -*- coding: utf-8 -*-
"""
Neuronas de entrada (receptoras).

Son fuentes de Poisson: no integran nada; el exterior fija su tasa de disparo
(Hz) con `Simulador.estimular(...)`.  Cada población representa la primera
neurona de una vía aferente (o, en las vías que hacen sinapsis antes de
cruzar, la neurona de proyección de segundo orden; se indica en cada caso).

El sufijo I / D es el LADO DEL CUERPO o del órgano (izquierdo / derecho), no
el hemisferio al que llega la información: los cruces los hacen las
proyecciones (genoma/tronco.py), como en la anatomía real.

Fuente: 01-anatomia/05-tronco-cerebelo.md (pares craneales),
04-funcional/03-sistemas-funcionales.md (vías sensoriales) y
01-anatomia/01-organizacion-general.md (órganos circunventriculares).
"""

CUERPO = ['pie', 'pierna', 'tronco', 'brazo', 'mano']
CARA = ['V1_oftalmica', 'V2_maxilar', 'V3_mandibular']
BANDAS = [f'f{i:02d}' for i in range(1, 13)]          # tonotopía: f01 graves ... f12 agudos
GLOMERULOS = [f'g{i:02d}' for i in range(1, 17)]      # 16 clases de receptor olfativo
SABORES = ['dulce', 'salado', 'acido', 'amargo', 'umami']
VESTIBULO = ['canal_horizontal', 'canal_anterior', 'canal_posterior', 'utriculo', 'saculo']
VISCERAS = ['barorreceptores', 'quimiorreceptores_O2', 'distension_gastrica', 'nausea_visceral']
HUMORAL = ['grelina_hambre', 'leptina_saciedad', 'glucosa', 'osmolaridad',
           'angiotensina_volemia', 'temperatura_central', 'toxinas_sangre', 'CO2_pH']
PIEL_T = CUERPO + ['cara']
PIEL_CT = ['pierna', 'tronco', 'brazo', 'cara']        # piel con vello: no hay fibras CT en palmas ni plantas


def poblaciones(G):
    def ent(nombre, n, region, via, doc, base, grupos=None, forma='hoja'):
        G.pob(nombre, 'RECEPTOR', n, region, grupos=grupos, forma=forma,
              via=via, doc=doc, n_min=4, extra={'tasa_base': base})

    # ---- par I: olfato
    ent('ent.olfato.{h}.orn', 800, 'olfactory_bulb', 'cn1',
        'neuronas receptoras olfativas de la mucosa nasal; cada grupo es una clase '
        'de receptor que converge en un glomérulo del bulbo', 3.0, GLOMERULOS, 'columna')
    # ---- par II: visión (células ganglionares de la retina)
    ent('ent.retina.{h}.nasal', 1200, 'retina', 'cn2',
        'células ganglionares de la hemirretina nasal del ojo de ese lado (ve el '
        'hemicampo temporal); sus axones CRUZAN en el quiasma. Grupos ON / OFF, '
        'cada uno una lámina retinotópica', 8.0, ['ON', 'OFF'])
    ent('ent.retina.{h}.temporal', 1200, 'retina', 'cn2',
        'células ganglionares de la hemirretina temporal (ve el hemicampo nasal); '
        'sus axones NO cruzan. Grupos ON / OFF retinotópicos', 8.0, ['ON', 'OFF'])
    ent('ent.retina.{h}.iprgc', 64, 'retina', 'cn2',
        'células ganglionares con melanopsina (luminancia ambiental): reflejo '
        'pupilar y sincronización circadiana', 2.0, forma='linea')
    # ---- par VIII: audición y equilibrio
    ent('ent.coclea.{h}.ganglio_espiral', 600, 'coclea', 'cn8',
        'neuronas del ganglio espiral (nervio coclear), ordenadas tonotópicamente', 10.0,
        BANDAS, 'columna')
    ent('ent.vestibular.{h}.ganglio', 200, 'coclea', 'cn8',
        'neuronas del ganglio vestibular (canales semicirculares y órganos otolíticos)',
        30.0, VESTIBULO, 'columna')
    # ---- pares VII, IX, X: gusto
    ent('ent.gusto.{h}.ganglios', 200, 'periferia', 'cn7/cn9/cn10',
        'aferentes gustativos (cuerda del tímpano, glosofaríngeo y vago), una '
        'línea marcada por cualidad', 3.0, SABORES, 'columna')
    # ---- tacto fino (columna dorsal - lemnisco medial y par V)
    ent('ent.tacto.{h}.cuerpo', 1000, 'periferia', 'columna dorsal',
        'mecanorreceptores cutáneos (neuronas del ganglio de la raíz dorsal) del '
        'hemicuerpo de ese lado, con somatotopía', 2.0, CUERPO)
    ent('ent.tacto.{h}.cara', 450, 'periferia', 'cn5',
        'mecanorreceptores de la cara (ganglio del trigémino), tres ramas', 2.0, CARA)
    # ---- propiocepción
    ent('ent.propio.{h}.cuerpo', 400, 'periferia', 'columna dorsal / espinocerebeloso',
        'husos musculares y órganos tendinosos; llegan al tálamo por la columna '
        'dorsal y al cerebelo por los tractos espinocerebelosos', 10.0, CUERPO)
    ent('ent.propio.{h}.mandibula', 60, 'periferia', 'cn5',
        'propioceptores de los músculos masticadores (núcleo mesencefálico del V)',
        10.0, forma='linea')
    # ---- dolor (vía espinotalámica y núcleo espinal del trigémino)
    ent('ent.dolor.{h}.cuerpo', 300, 'periferia', 'espinotalámico',
        'nociceptores del hemicuerpo; la población representa la neurona de '
        'proyección del asta dorsal, cuyo axón cruza en la médula', 0.5, CUERPO)
    ent('ent.dolor.{h}.cara', 90, 'periferia', 'cn5',
        'nociceptores de la cara (núcleo espinal del trigémino)', 0.5, CARA)
    # ---- temperatura cutánea
    ent('ent.calor.{h}.piel', 180, 'periferia', 'espinotalámico',
        'termorreceptores de calor de la piel', 3.0, PIEL_T)
    ent('ent.frio.{h}.piel', 180, 'periferia', 'espinotalámico',
        'termorreceptores de frío de la piel', 3.0, PIEL_T)
    # ---- tacto afectivo: aferentes C táctiles (Olausson 2002; Löken 2009; McGlone 2014)
    ent('ent.tacto_afectivo.{h}.piel', 120, 'periferia', 'espinotalámico (lámina I)',
        'aferentes C táctiles (CT) de la piel con vello: responden a la caricia lenta (1-10 cm/s) y suave, '
        'mejor a la temperatura de la piel; no las hay en la palma ni en la planta', 1.0, PIEL_CT)
    # ---- aferentes viscerales (pares IX y X -> núcleo del tracto solitario)
    ent('ent.visceral.{h}.vago', 192, 'periferia', 'cn9/cn10',
        'aferentes viscerales generales: presión arterial, oxígeno, distensión '
        'gástrica y malestar visceral', 4.0, VISCERAS, 'columna')
    # ---- sensores humorales centrales (órganos circunventriculares e hipotálamo)
    ent('ent.humoral.M.sensores', 384, 'hypothalamus', 'sangre / LCR',
        'neuronas sensibles a señales de la sangre: arcuato (grelina, leptina, '
        'glucosa), OVLT y órgano subfornical (osmolaridad, angiotensina), área '
        'preóptica (temperatura), área postrema (toxinas) y quimiorreceptores '
        'centrales del bulbo (CO2/pH)', 5.0, HUMORAL, 'columna')
