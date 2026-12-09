# -*- coding: utf-8 -*-
"""
Neocorteza: 36 áreas del atlas x 2 hemisferios x 9 poblaciones laminares.

Fuentes en la base de conocimiento:
  * 02-celular/05-citoarquitectura-capas-corticales.md  (flujo canónico
    tálamo -> L4 -> L2/3 -> L5 -> subcortical; L6 -> tálamo; patrón laminar
    de las conexiones ascendentes y descendentes; corteza granular/agranular)
  * 02-celular/02-tipos-de-neuronas.md  (IT/ET/CT; PV, SST, VIP, Lamp5)
  * 01-anatomia/06-sustancia-blanca-tractos.md  (extremos de cada fascículo)
  * 04-funcional/02-redes-cerebrales-intrinsecas.md  (jerarquía de Mesulam)
"""

# poblaciones del microcircuito: nombre -> tipo celular
CAPAS = (('L23_IT', 'PIR_IT'), ('L4', 'ESTRELLADA'), ('L5_IT', 'PIR_IT'),
         ('L5_ET', 'PIR_ET'), ('L6_CT', 'PIR_CT'), ('PV', 'PV'), ('SST', 'SST'),
         ('VIP', 'VIP'), ('LAMP5', 'LAMP5'))

# fracción de neuronas por población según el tipo laminar del área
LAMINAR = {
    #          L23    L4    L5IT  L5ET  L6CT   PV    SST   VIP   LAMP5
    'konio': (0.25, 0.22, 0.08, 0.04, 0.13, 0.11, 0.08, 0.06, 0.03),
    'gran':  (0.28, 0.16, 0.10, 0.05, 0.13, 0.11, 0.08, 0.06, 0.03),
    'disgr': (0.31, 0.08, 0.12, 0.07, 0.14, 0.11, 0.08, 0.06, 0.03),
    'agran': (0.33, 0.03, 0.14, 0.09, 0.13, 0.11, 0.08, 0.06, 0.03),
}

# área: (peso relativo de superficie, tipo laminar, nivel jerárquico, red I, red D, descripción)
# niveles: 1 primaria, 2 unimodal, 3 heteromodal, 4 paralímbica, 5 límbica
AREAS = {
    'v1':            (4.5, 'konio', 1.0, 'visual', 'visual', 'corteza visual primaria (BA17)'),
    'v2v3':          (5.0, 'gran', 1.5, 'visual', 'visual', 'V2/V3 (BA18)'),
    'v4':            (2.0, 'gran', 2.0, 'visual', 'visual', 'V4 (vía ventral, color/forma)'),
    'v5mt':          (0.8, 'gran', 2.0, 'dorsal_attention', 'dorsal_attention', 'V5/MT (movimiento)'),
    'visual_assoc':  (4.0, 'gran', 2.0, 'visual', 'visual', 'asociación visual (BA19)'),
    'fusiform':      (3.0, 'gran', 2.5, 'visual', 'visual', 'giro fusiforme (BA37; caras, objetos)'),
    'itg':           (4.0, 'gran', 2.5, 'default', 'default', 'giro temporal inferior (BA20)'),
    'a1':            (0.8, 'konio', 1.0, 'somatomotor', 'somatomotor', 'corteza auditiva primaria (BA41)'),
    'stg':           (3.0, 'gran', 2.0, 'somatomotor', 'somatomotor', 'giro temporal superior (BA22)'),
    'wernicke':      (1.5, 'gran', 3.0, 'language', 'ventral_attention', 'área de Wernicke / unión temporoparietal (BA22p)'),
    'mtg':           (4.5, 'gran', 3.0, 'default', 'default', 'giro temporal medio (BA21)'),
    'temporal_pole': (2.0, 'disgr', 4.0, 'limbic', 'limbic', 'polo temporal (BA38)'),
    's1':            (3.0, 'konio', 1.0, 'somatomotor', 'somatomotor', 'corteza somatosensorial primaria (BA3,1,2)'),
    'operculum':     (1.5, 'gran', 2.0, 'somatomotor', 'somatomotor', 'opérculo parietal / S2 y corteza gustativa (BA43)'),
    'spl':           (4.0, 'gran', 2.5, 'dorsal_attention', 'dorsal_attention', 'lóbulo parietal superior (BA5,7)'),
    'precuneus':     (3.0, 'gran', 3.0, 'default', 'default', 'precúneo (BA7m)'),
    'smg':           (3.0, 'gran', 3.0, 'frontoparietal', 'ventral_attention', 'giro supramarginal (BA40)'),
    'angular':       (3.0, 'gran', 3.0, 'default', 'default', 'giro angular (BA39)'),
    'm1':            (2.5, 'agran', 1.0, 'somatomotor', 'somatomotor', 'corteza motora primaria (BA4)'),
    'premotor':      (3.0, 'agran', 2.0, 'dorsal_attention', 'dorsal_attention', 'corteza premotora lateral (BA6)'),
    'sma':           (1.5, 'agran', 2.0, 'somatomotor', 'somatomotor', 'área motora suplementaria (BA6 medial)'),
    'fef':           (1.0, 'disgr', 2.5, 'dorsal_attention', 'dorsal_attention', 'campo ocular frontal (BA8)'),
    'broca':         (2.0, 'gran', 3.0, 'language', 'ventral_attention', 'área de Broca (BA44/45)'),
    'dlpfc':         (6.0, 'gran', 3.0, 'frontoparietal', 'frontoparietal', 'prefrontal dorsolateral (BA9/46)'),
    'dmpfc':         (3.0, 'gran', 3.0, 'default', 'default', 'prefrontal dorsomedial (BA9m)'),
    'vlpfc':         (2.0, 'gran', 3.0, 'language', 'ventral_attention', 'prefrontal ventrolateral (BA47)'),
    'frontopolar':   (2.5, 'gran', 3.5, 'frontoparietal', 'frontoparietal', 'polo frontal (BA10)'),
    'ofc':           (3.5, 'disgr', 4.0, 'limbic', 'limbic', 'corteza orbitofrontal (BA11)'),
    'vmpfc':         (2.5, 'disgr', 4.0, 'default', 'default', 'prefrontal ventromedial (BA10m/11m)'),
    'acc':           (2.5, 'agran', 4.0, 'salience', 'salience', 'cingulada anterior (BA24/32/25)'),
    'pcc':           (2.0, 'disgr', 3.5, 'default', 'default', 'cingulada posterior (BA23/31)'),
    'retrosplenial': (1.0, 'disgr', 4.0, 'default', 'default', 'corteza retroesplenial (BA29/30)'),
    'parahippocampal': (1.5, 'disgr', 4.0, 'default', 'default', 'giro parahipocampal (BA36)'),
    'entorhinal':    (0.8, 'agran', 5.0, 'default', 'default', 'corteza entorrinal (BA28), puerta del hipocampo'),
    'insula_ant':    (1.2, 'agran', 4.0, 'salience', 'salience', 'ínsula anterior (agranular)'),
    'insula_post':   (1.2, 'gran', 1.5, 'somatomotor', 'somatomotor', 'ínsula posterior (interocepción, vestibular)'),
}

# ---------------------------------------------------------------------------
# Peso máximo de cada clase de sinapsis excitadora (parámetros del modelo).
# Las vías «conductoras» (flujo canónico entre capas y proyecciones ascendentes
# entre áreas) son más fuertes que las recurrentes dentro de una capa y que las
# descendentes, que modulan.  Sin esa asimetría la actividad reverbera en cada
# área y no se propaga por la jerarquía.
# ---------------------------------------------------------------------------
W_REC = 0.035       # recurrente dentro de la misma capa
W_COL = 0.10        # flujo canónico entre capas: L4 -> L2/3 -> L5 -> L6
W_FF = 0.14         # ascendente entre áreas (conductora)
W_FB = 0.04         # descendente entre áreas (moduladora)
W_LAT = 0.06        # entre áreas del mismo nivel y callosa
W_EI = 0.07         # sobre interneuronas
CANONICO = {('L4', 'L23_IT'), ('L23_IT', 'L5_IT'), ('L23_IT', 'L5_ET'), ('L5_IT', 'L6_CT'),
            ('L4', 'L5_IT'), ('L4', 'L5_ET')}

# ---------------------------------------------------------------------------
# Microcircuito local: (origen, destino, grado de entrada k)
# ---------------------------------------------------------------------------
LOCAL_EXC = [
    ('L4', 'L23_IT', 16), ('L4', 'L4', 8), ('L4', 'L5_IT', 5), ('L4', 'L5_ET', 3),
    ('L4', 'PV', 10), ('L4', 'SST', 3),
    ('L23_IT', 'L23_IT', 18), ('L23_IT', 'L5_IT', 14), ('L23_IT', 'L5_ET', 14),
    ('L23_IT', 'L6_CT', 4), ('L23_IT', 'PV', 14), ('L23_IT', 'SST', 12),
    ('L23_IT', 'VIP', 8), ('L23_IT', 'LAMP5', 6),
    ('L5_IT', 'L5_IT', 10), ('L5_IT', 'L5_ET', 10), ('L5_IT', 'L23_IT', 6),
    ('L5_IT', 'L6_CT', 10), ('L5_IT', 'PV', 8), ('L5_IT', 'SST', 8),
    ('L5_ET', 'L5_ET', 5), ('L5_ET', 'PV', 4), ('L5_ET', 'SST', 4),
    ('L6_CT', 'L4', 8), ('L6_CT', 'L6_CT', 6), ('L6_CT', 'PV', 6), ('L6_CT', 'L5_IT', 4),
]
LOCAL_INH = [
    # PV: inhibición perisomática de todas las principales
    ('PV', 'L23_IT', 14, 'inh'), ('PV', 'L4', 14, 'inh'), ('PV', 'L5_IT', 14, 'inh'),
    ('PV', 'L5_ET', 14, 'inh'), ('PV', 'L6_CT', 12, 'inh'), ('PV', 'PV', 12, 'mutua'),
    # SST: inhibición dendrítica
    ('SST', 'L23_IT', 10, 'inh'), ('SST', 'L4', 4, 'inh'), ('SST', 'L5_IT', 10, 'inh'),
    ('SST', 'L5_ET', 10, 'inh'), ('SST', 'L6_CT', 6, 'inh'), ('SST', 'PV', 6, 'fija'),
    ('SST', 'VIP', 4, 'fija'),
    # VIP: desinhibición
    ('VIP', 'SST', 12, 'fija'), ('VIP', 'PV', 3, 'fija'),
    # Lamp5 / neurogliaforme: inhibición lenta sobre las dendritas apicales
    ('LAMP5', 'L23_IT', 6, 'fija'), ('LAMP5', 'L5_IT', 4, 'fija'), ('LAMP5', 'L5_ET', 4, 'fija'),
]

# ---------------------------------------------------------------------------
# Conexiones entre áreas (mismo hemisferio): (a, b, tracto, fuerza)
# 'u' = fibras en U / asociación corta.  La dirección ascendente o descendente
# la decide el nivel jerárquico de cada área.
# ---------------------------------------------------------------------------
ENLACES = [
    # --- sistema visual: vías ventral y dorsal
    ('v1', 'v2v3', 'u', 2.0), ('v2v3', 'v4', 'u', 1.5), ('v2v3', 'v5mt', 'u', 1.0),
    ('v1', 'v5mt', 'u', 0.6), ('v2v3', 'visual_assoc', 'u', 1.5),
    ('v4', 'fusiform', 'ilf', 1.5), ('v4', 'itg', 'ilf', 1.0), ('fusiform', 'itg', 'u', 1.0),
    ('fusiform', 'temporal_pole', 'ilf', 0.8), ('itg', 'temporal_pole', 'ilf', 1.0),
    ('visual_assoc', 'spl', 'u', 1.2), ('v5mt', 'spl', 'u', 1.0),
    ('visual_assoc', 'angular', 'u', 0.8), ('v5mt', 'fef', 'slf2', 0.6),
    ('v4', 'visual_assoc', 'vof', 0.8), ('fusiform', 'visual_assoc', 'vof', 0.6),
    ('fusiform', 'angular', 'vof', 0.5),
    ('visual_assoc', 'vlpfc', 'ifof', 0.5), ('v2v3', 'ofc', 'ifof', 0.3),
    ('fusiform', 'ofc', 'ifof', 0.4), ('visual_assoc', 'broca', 'ifof', 0.3),
    # --- sistema auditivo y lenguaje (doble vía)
    ('a1', 'stg', 'u', 2.0), ('stg', 'wernicke', 'u', 1.5), ('stg', 'mtg', 'u', 1.0),
    ('stg', 'temporal_pole', 'mdlf', 0.6), ('stg', 'angular', 'mdlf', 0.6),
    ('stg', 'spl', 'mdlf', 0.4),
    ('wernicke', 'broca', 'arcuate', 1.5), ('wernicke', 'premotor', 'arcuate', 0.8),
    ('mtg', 'broca', 'arcuate', 0.8), ('wernicke', 'smg', 'arcuate', 1.0),
    ('wernicke', 'angular', 'arcuate', 0.8), ('smg', 'broca', 'slf3', 1.0),
    ('wernicke', 'mtg', 'u', 1.0), ('mtg', 'angular', 'u', 0.8),
    ('mtg', 'temporal_pole', 'u', 0.8), ('mtg', 'itg', 'u', 1.0),
    ('temporal_pole', 'vlpfc', 'uncinate', 0.6),
    # --- somatomotor
    ('s1', 'm1', 'u', 2.0), ('s1', 'operculum', 'u', 1.5), ('s1', 'spl', 'u', 1.5),
    ('s1', 'smg', 'u', 0.8), ('operculum', 'insula_post', 'u', 1.2),
    ('operculum', 'premotor', 'u', 0.5),
    ('m1', 'premotor', 'u', 2.0), ('m1', 'sma', 'u', 1.5), ('premotor', 'sma', 'u', 1.0),
    ('sma', 'broca', 'fat', 1.0),
    ('spl', 'premotor', 'slf1', 1.2), ('spl', 'sma', 'slf1', 0.6),
    ('precuneus', 'sma', 'slf1', 0.4), ('precuneus', 'dmpfc', 'slf1', 0.5),
    ('spl', 'fef', 'slf1', 1.0), ('premotor', 'fef', 'u', 0.8), ('fef', 'dlpfc', 'u', 1.0),
    ('smg', 'premotor', 'slf3', 1.0), ('smg', 'vlpfc', 'slf3', 0.8),
    # --- frontoparietal / ejecutivo
    ('angular', 'dlpfc', 'slf2', 1.2), ('spl', 'dlpfc', 'slf2', 0.8), ('smg', 'dlpfc', 'slf2', 0.6),
    ('dlpfc', 'vlpfc', 'u', 1.0), ('dlpfc', 'frontopolar', 'u', 1.0), ('dlpfc', 'dmpfc', 'u', 1.0),
    ('dlpfc', 'acc', 'u', 1.0), ('dlpfc', 'premotor', 'u', 1.0), ('dlpfc', 'ofc', 'u', 0.6),
    ('dlpfc', 'sma', 'u', 0.5),
    ('vlpfc', 'ofc', 'u', 1.0), ('vlpfc', 'broca', 'u', 1.2), ('vlpfc', 'insula_ant', 'u', 0.8),
    ('frontopolar', 'ofc', 'u', 0.8), ('frontopolar', 'vmpfc', 'u', 0.8),
    ('frontopolar', 'dmpfc', 'u', 0.8),
    ('broca', 'premotor', 'u', 1.0), ('broca', 'insula_ant', 'u', 0.6),
    # --- red por defecto / cíngulo
    ('pcc', 'precuneus', 'u', 1.5), ('pcc', 'retrosplenial', 'u', 1.5),
    ('pcc', 'vmpfc', 'cingulum', 1.0), ('pcc', 'dmpfc', 'cingulum', 0.8),
    ('pcc', 'acc', 'cingulum', 1.0), ('pcc', 'angular', 'u', 1.0),
    ('pcc', 'parahippocampal', 'cingulum', 0.8),
    ('retrosplenial', 'parahippocampal', 'cingulum', 1.0),
    ('retrosplenial', 'entorhinal', 'cingulum', 0.6),
    ('precuneus', 'angular', 'u', 1.0), ('precuneus', 'spl', 'u', 1.0),
    ('precuneus', 'parahippocampal', 'cingulum', 0.4),
    ('vmpfc', 'dmpfc', 'u', 1.0), ('vmpfc', 'acc', 'u', 1.5), ('vmpfc', 'ofc', 'u', 1.5),
    ('acc', 'dmpfc', 'u', 1.0), ('acc', 'sma', 'u', 0.8), ('acc', 'premotor', 'u', 0.4),
    ('acc', 'ofc', 'u', 0.8),
    ('parahippocampal', 'entorhinal', 'u', 2.0), ('parahippocampal', 'fusiform', 'u', 1.0),
    ('parahippocampal', 'itg', 'u', 0.6), ('entorhinal', 'temporal_pole', 'u', 0.8),
    ('itg', 'entorhinal', 'u', 0.6),
    # --- saliencia / ínsula
    ('insula_ant', 'acc', 'u', 1.5), ('insula_ant', 'insula_post', 'u', 1.5),
    ('insula_ant', 'ofc', 'u', 1.0), ('insula_ant', 'temporal_pole', 'uncinate', 0.6),
    ('insula_post', 'stg', 'u', 0.5),
    # --- límbico (fascículo uncinado)
    ('temporal_pole', 'ofc', 'uncinate', 1.2), ('temporal_pole', 'frontopolar', 'uncinate', 0.5),
    ('entorhinal', 'ofc', 'uncinate', 0.5), ('parahippocampal', 'ofc', 'uncinate', 0.4),
    ('temporal_pole', 'vmpfc', 'uncinate', 0.6),
]

# lateralización documentada: lenguaje a la izquierda, atención espacial a la derecha
LATERAL = {
    'arcuate': {'I': 1.4, 'D': 0.7},
    'fat': {'I': 1.2, 'D': 0.9},
    'slf3': {'I': 0.9, 'D': 1.2},
    'slf2': {'I': 0.95, 'D': 1.15},
}

# conexiones comisurales homotópicas: factor por área (las primarias, escasas)
CALLOSO_F = {'v1': 0.3, 's1': 0.5, 'm1': 0.5, 'a1': 0.6}
COMISURA_ANTERIOR = ('temporal_pole', 'itg', 'entorhinal')

DOC_CAPA = {
    'L23_IT': 'piramidales de L2/3: salida corticocortical ascendente y callosa',
    'L4': 'espinosas de L4: entrada talámica',
    'L5_IT': 'piramidales IT de L5: corticocortical descendente y corticoestriatal',
    'L5_ET': 'piramidales ET de L5: salida subcortical (tálamo de orden superior, estriado, tronco, médula)',
    'L6_CT': 'piramidales de L6: retroalimentación corticotalámica',
    'PV': 'interneuronas PV', 'SST': 'interneuronas SST', 'VIP': 'interneuronas VIP',
    'LAMP5': 'interneuronas Lamp5 / neurogliaformes',
}


def granular(area):
    """¿Tiene el área una capa 4 capaz de recibir la entrada ascendente?"""
    return AREAS[area][1] in ('konio', 'gran', 'disgr')


def poblaciones(G):
    for a, (peso, lam, nivel, red_i, red_d, doc) in AREAS.items():
        fr = LAMINAR[lam]
        for (capa, tipo), f in zip(CAPAS, fr):
            G.pob(f'ctx.{a}.{{h}}.{capa}', tipo, peso * f, a, division='corteza',
                  ajustable='corteza', n_min=4,
                  doc=f'{doc}: {DOC_CAPA[capa]}',
                  extra={'red_I': red_i, 'red_D': red_d, 'laminar': lam, 'nivel': nivel})


def conexiones(G):
    # ---------------- microcircuito local ----------------
    for a in AREAS:
        pre = f'ctx.{a}.{{h}}.'
        for o, d, k in LOCAL_EXC:
            if d in ('PV', 'SST', 'VIP', 'LAMP5'):
                w = W_EI
            elif (o, d) in CANONICO:
                w = W_COL
            elif o == d:
                w = W_REC
            else:
                w = W_FB
            G.con(pre + o, pre + d, k, w=w, sigma=0.12, via='local')
        for o, d, k, regla in LOCAL_INH:
            if o == 'LAMP5':
                G.con(pre + o, pre + d, k, regla='fija', w=0.012, sigma=0.2, via='local')
            elif regla == 'inh':
                G.con(pre + o, pre + d, k, regla='inh', w=0.18, sigma=0.12, via='local')
            elif regla == 'mutua':
                # inhibición recíproca entre PV: limita su ganancia y deja responder a las piramidales
                G.con(pre + o, pre + d, k, regla='fija', w=0.16, sigma=0.12, via='local')
            else:
                G.con(pre + o, pre + d, k, regla='fija', w=0.07, sigma=0.12, via='local')

    # ---------------- asociación intrahemisférica ----------------
    for a, b, via, f in ENLACES:
        na, nb = AREAS[a][2], AREAS[b][2]
        lat = LATERAL.get(via)
        if na < nb:
            _ascendente(G, a, b, via, f, lat)
            _descendente(G, b, a, via, f, lat)
        elif nb < na:
            _ascendente(G, b, a, via, f, lat)
            _descendente(G, a, b, via, f, lat)
        else:
            _lateral(G, a, b, via, f, lat)
            _lateral(G, b, a, via, f, lat)

    # ---------------- comisuras ----------------
    for a in AREAS:
        f = CALLOSO_F.get(a, 1.0)
        via = 'anterior_commissure' if a in COMISURA_ANTERIOR else 'corpus_callosum'
        G.con(f'ctx.{a}.{{h}}.L23_IT', f'ctx.{a}.{{c}}.L23_IT', 5 * f, via=via, sigma=0.15, w=W_LAT)
        G.con(f'ctx.{a}.{{h}}.L23_IT', f'ctx.{a}.{{c}}.PV', 1.5 * f, via=via, sigma=0.15, w=W_EI)
        G.con(f'ctx.{a}.{{h}}.L5_IT', f'ctx.{a}.{{c}}.L5_IT', 3 * f, via=via, sigma=0.15, w=W_LAT)
        G.con(f'ctx.{a}.{{h}}.L5_IT', f'ctx.{a}.{{c}}.L5_ET', 1.5 * f, via=via, sigma=0.15, w=W_LAT)


def _ascendente(G, o, d, via, f, lat):
    """Supragranular -> capa 4 del área superior (patrón «feedforward»)."""
    po, pd = f'ctx.{o}.{{h}}.', f'ctx.{d}.{{h}}.'
    if granular(d):
        G.con(po + 'L23_IT', pd + 'L4', 9 * f, via=via, sigma=0.18, lat=lat, w=W_FF)
        G.con(po + 'L23_IT', pd + 'L23_IT', 3 * f, via=via, sigma=0.18, lat=lat, w=W_FF)
    else:
        G.con(po + 'L23_IT', pd + 'L23_IT', 10 * f, via=via, sigma=0.18, lat=lat, w=W_FF)
    G.con(po + 'L5_IT', pd + 'L5_IT', 3 * f, via=via, sigma=0.18, lat=lat, w=W_FF)
    G.con(po + 'L23_IT', pd + 'PV', 2 * f, via=via, sigma=0.18, w=W_EI, lat=lat)


def _descendente(G, o, d, via, f, lat):
    """Infragranular -> capas 1-2/3 y 5 del área inferior (patrón «feedback»)."""
    po, pd = f'ctx.{o}.{{h}}.', f'ctx.{d}.{{h}}.'
    G.con(po + 'L5_IT', pd + 'L23_IT', 3 * f, via=via, sigma=0.25, lat=lat, w=W_FB)
    G.con(po + 'L5_IT', pd + 'L5_IT', 2 * f, via=via, sigma=0.25, lat=lat, w=W_FB)
    G.con(po + 'L5_IT', pd + 'L5_ET', 2 * f, via=via, sigma=0.25, lat=lat, w=W_FB)
    G.con(po + 'L23_IT', pd + 'L23_IT', 1.5 * f, via=via, sigma=0.25, lat=lat, w=W_FB)
    G.con(po + 'L5_IT', pd + 'VIP', 3 * f, via=via, sigma=0.25, w=W_EI, lat=lat)
    G.con(po + 'L5_IT', pd + 'LAMP5', 2 * f, via=via, sigma=0.25, w=W_EI, lat=lat)
    G.con(po + 'L5_IT', pd + 'SST', 1 * f, via=via, sigma=0.25, w=W_EI, lat=lat)


def _lateral(G, o, d, via, f, lat):
    """Áreas del mismo nivel: terminación columnar en todas las capas."""
    po, pd = f'ctx.{o}.{{h}}.', f'ctx.{d}.{{h}}.'
    G.con(po + 'L23_IT', pd + 'L23_IT', 5 * f, via=via, sigma=0.2, lat=lat, w=W_LAT)
    if granular(d):
        G.con(po + 'L23_IT', pd + 'L4', 3 * f, via=via, sigma=0.2, lat=lat, w=W_LAT)
    G.con(po + 'L5_IT', pd + 'L5_IT', 3 * f, via=via, sigma=0.2, lat=lat, w=W_LAT)
    G.con(po + 'L5_IT', pd + 'L23_IT', 2 * f, via=via, sigma=0.2, lat=lat, w=W_LAT)
    G.con(po + 'L23_IT', pd + 'PV', 1.5 * f, via=via, sigma=0.2, w=W_EI, lat=lat)
    G.con(po + 'L5_IT', pd + 'VIP', 1.5 * f, via=via, sigma=0.2, w=W_EI, lat=lat)
