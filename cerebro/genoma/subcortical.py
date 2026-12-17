# -*- coding: utf-8 -*-
"""
Estructuras subcorticales del prosencéfalo: tálamo, ganglios basales,
formación hipocampal, sistema olfatorio, amígdala, claustro, prosencéfalo
basal, septum, habénula e hipotálamo.

Fuente principal: 01-anatomia/04-estructuras-subcorticales.md (núcleos
talámicos con sus aferencias y dianas, vías directa/indirecta/hiperdirecta,
cinco bucles de Alexander, circuito de Papez, circuito trisináptico, grupos de
la amígdala, núcleos hipotalámicos) y 04-funcional/03-sistemas-funcionales.md
(memoria, emoción, sueño-vigilia).
"""
from .corteza import AREAS, granular

W_REL = 0.12     # sinapsis «conductora» innata
W_INH = 0.12     # inhibición innata
# Homeostasis lenta (la de la necesidad social): 20 veces más lenta que la del resto de la red.  La
# homeostasis general (≈ 1 min) borra cualquier respuesta sostenida; una soledad dura horas.
LENTA = 0.05
# El termostato (preóptico sensible al calor, dorsomedial, rafe pálido y la salida simpática) no tiene
# homeostasis en el adulto: el desarrollo calibra su punto de trabajo y después se queda así.  Con la
# homeostasis lenta se acostumbraba a una cama caliente: subía su punto de consigna, el cuerpo dejaba
# de sudar y se recalentaba (una retroalimentación positiva).  El punto de consigna real es estable, y
# la aclimatación al calor tarda días y va en sentido contrario: se empieza a sudar antes, con menos
# temperatura central (Périard 2015).
TERMOSTATO = 0.0
# Los núcleos del interruptor sueño-vigilia (Saper y otros 2010) cambian de tasa con el estado: los de la
# vigilia callan al dormir y el VLPO, al revés.  En el adulto no tienen homeostasis: la de la red (≈ 1 min)
# deshacía el cambio en cuanto se producía, y la real tarda días (Hengen y otros 2016).  Una lenta que solo
# actuara despierto tampoco servía: con la presión de sueño alta, el VLPO dispara despierto por encima de su
# objetivo y los núcleos de la vigilia por debajo, y los iba acostumbrando a la presión.
INTERRUPTOR = dict(homeostasis=0.0)
W_LENTA = 0.20   # componente lento (NMDA) de las vías de avance del hipocampo; peso fijo

# núcleo talámico: (región del atlas, neuronas por lado, descripción)
NUCLEOS = {
    'lgn':      ('th_lgn', 1200, 'cuerpo geniculado lateral (relevo visual de primer orden)'),
    'mgn':      ('th_mgn', 700, 'cuerpo geniculado medial (relevo auditivo)'),
    'vpl':      ('th_vp', 900, 'ventral posterolateral (tacto y propiocepción del cuerpo)'),
    'vpm':      ('th_vp', 450, 'ventral posteromedial (cara)'),
    'vpmpc':    ('th_vp', 150, 'VPM parvocelular / VMpo (gusto, víscera, temperatura)'),
    'vl':       ('th_vavl', 1000, 'ventral lateral (relevo motor: cerebelo -> M1)'),
    'va':       ('th_vavl', 700, 'ventral anterior (relevo motor: ganglios basales -> premotora)'),
    'md':       ('th_md', 1100, 'mediodorsal (relevo de orden superior prefrontal)'),
    'an':       ('th_anterior', 500, 'núcleos anteriores (circuito de Papez)'),
    'lp':       ('th_lp', 600, 'lateral posterior / lateral dorsal (parietal)'),
    'pulvinar': ('th_pulvinar', 1400, 'pulvinar (orden superior visual y de asociación)'),
    'il':       ('th_intralaminar', 500, 'intralaminares (centromediano, parafascicular, CL): activación'),
    'lm':       ('th_intralaminar', 300, 'línea media (reuniens, paraventricular): límbico'),
}

# área cortical -> [(núcleo, k talamocortical, subintervalo destino o None)]
TALAMO_DE = {
    'v1': [('lgn', 16, None)], 'v2v3': [('pulvinar', 6, None)], 'v4': [('pulvinar', 6, None)],
    'v5mt': [('pulvinar', 6, None)], 'visual_assoc': [('pulvinar', 6, None)],
    'fusiform': [('pulvinar', 5, None)], 'itg': [('pulvinar', 5, None)],
    'a1': [('mgn', 16, None)], 'stg': [('mgn', 5, None), ('pulvinar', 4, None)],
    'wernicke': [('pulvinar', 5, None)], 'mtg': [('pulvinar', 5, None)],
    'temporal_pole': [('pulvinar', 3, None), ('md', 2, None)],
    's1': [('vpl', 12, (0.0, 0.7)), ('vpm', 12, (0.7, 1.0))],
    'operculum': [('vpl', 4, (0.0, 0.7)), ('vpm', 4, (0.7, 1.0)), ('vpmpc', 5, None)],
    'insula_post': [('vpmpc', 6, None), ('vpl', 3, None)],
    'insula_ant': [('vpmpc', 4, None), ('md', 4, None)],
    'm1': [('vl', 12, None)], 'premotor': [('vl', 6, None), ('va', 6, None)],
    'sma': [('vl', 5, None), ('va', 7, None)], 'fef': [('va', 5, None), ('md', 5, None)],
    'broca': [('va', 4, None), ('md', 4, None)],
    'dlpfc': [('md', 10, None), ('va', 3, None)], 'vlpfc': [('md', 8, None)],
    'dmpfc': [('md', 8, None)], 'ofc': [('md', 8, None), ('lm', 2, None)],
    'vmpfc': [('md', 6, None), ('lm', 4, None)], 'frontopolar': [('md', 8, None)],
    'acc': [('an', 5, None), ('md', 5, None), ('lm', 2, None)],
    'pcc': [('an', 5, None), ('lp', 5, None)], 'retrosplenial': [('an', 8, None), ('lp', 3, None)],
    'spl': [('lp', 8, None), ('pulvinar', 3, None)], 'precuneus': [('lp', 6, None), ('pulvinar', 3, None)],
    'smg': [('pulvinar', 5, None), ('lp', 3, None)], 'angular': [('pulvinar', 6, None), ('lp', 2, None)],
    'entorhinal': [('lm', 5, None)], 'parahippocampal': [('lm', 3, None), ('pulvinar', 3, None)],
}
ORDEN_SUPERIOR = ('md', 'pulvinar', 'lp', 'lm')

# bucles corticoestriatales (Alexander): (área, diana, subintervalo, k desde L5_IT ipsilateral)
ESTRIADO_DE = [
    # motor -> putamen
    ('m1', 'putamen', None, 9), ('sma', 'putamen', None, 6), ('premotor', 'putamen', None, 7),
    ('s1', 'putamen', None, 7), ('operculum', 'putamen', None, 2), ('spl', 'putamen', None, 3),
    # oculomotor -> cuerpo del caudado
    ('fef', 'caudate', (0.0, 0.3), 12), ('dlpfc', 'caudate', (0.0, 0.3), 8),
    ('spl', 'caudate', (0.0, 0.3), 6), ('angular', 'caudate', (0.0, 0.3), 4),
    # prefrontal dorsolateral -> cabeza del caudado
    ('dlpfc', 'caudate', (0.3, 0.7), 14), ('frontopolar', 'caudate', (0.3, 0.7), 5),
    ('dmpfc', 'caudate', (0.3, 0.7), 5), ('smg', 'caudate', (0.3, 0.7), 3),
    ('premotor', 'caudate', (0.3, 0.7), 3),
    # orbitofrontal lateral -> caudado ventromedial
    ('ofc', 'caudate', (0.7, 1.0), 12), ('vlpfc', 'caudate', (0.7, 1.0), 8),
    ('stg', 'caudate', (0.7, 1.0), 3), ('itg', 'caudate', (0.7, 1.0), 4),
    ('acc', 'caudate', (0.7, 1.0), 3),
    # límbico -> accumbens
    ('acc', 'accumbens', None, 8), ('vmpfc', 'accumbens', None, 9), ('ofc', 'accumbens', None, 6),
    ('entorhinal', 'accumbens', None, 3), ('temporal_pole', 'accumbens', None, 3),
    ('insula_ant', 'accumbens', None, 3),
]
HIPERDIRECTA = [('m1', 3), ('premotor', 2.5), ('sma', 2.5), ('fef', 1.5), ('dlpfc', 1.5),
                ('acc', 1), ('broca', 1.5)]
CLAUSTRO_CON = ['acc', 'dlpfc', 'insula_ant', 'ofc', 'premotor', 'm1', 's1', 'spl',
                'angular', 'stg', 'v2v3', 'visual_assoc', 'pcc']
AMIGDALA_DE = [('stg', 3), ('itg', 4), ('fusiform', 3), ('temporal_pole', 5), ('insula_ant', 4),
               ('insula_post', 3), ('ofc', 5), ('vmpfc', 5), ('acc', 4), ('entorhinal', 4),
               ('parahippocampal', 3)]
AMIGDALA_A = [('ofc', 3), ('vmpfc', 3), ('acc', 3), ('insula_ant', 3), ('temporal_pole', 2),
              ('entorhinal', 3), ('fusiform', 1.5), ('itg', 1.5)]


def sectores_trn():
    """Subintervalo del núcleo reticular asignado a cada núcleo de relevo."""
    total = float(sum(n for _, n, _ in NUCLEOS.values()))
    sec, x = {}, 0.0
    for nuc, (_, n, _) in NUCLEOS.items():
        sec[nuc] = (x, x + n / total)
        x += n / total
    return sec


def poblaciones(G):
    # ---------------- tálamo ----------------
    for nuc, (reg, n, doc) in NUCLEOS.items():
        G.pob('tal.' + nuc + '.{h}.TC', 'TC', n, reg, doc=doc)
    G.pob('tal.trn.{h}.TRN', 'TRN', 1200, 'th_reticular',
          doc='núcleo reticular: cada sector inhibe a su núcleo de relevo')
    # ---------------- ganglios basales ----------------
    for est, (d1, d2, fsi, chi) in {'caudate': (1380, 1380, 150, 90),
                                    'putamen': (1850, 1850, 190, 110),
                                    'accumbens': (730, 730, 90, 50)}.items():
        G.pob(f'gb.{est}.' + '{h}.dMSN', 'MSN_D1', d1, est, doc=f'{est}: espinosas medias de la vía directa (D1)')
        G.pob(f'gb.{est}.' + '{h}.iMSN', 'MSN_D2', d2, est, doc=f'{est}: espinosas medias de la vía indirecta (D2)')
        G.pob(f'gb.{est}.' + '{h}.FSI', 'FSI', fsi, est, doc=f'{est}: interneuronas GABA de disparo rápido')
        G.pob(f'gb.{est}.' + '{h}.ChI', 'CHI', chi, est, doc=f'{est}: interneuronas colinérgicas')
    G.pob('gb.gpe.{h}.GABA', 'GPE', 500, 'gpe', doc='globo pálido externo')
    G.pob('gb.gpi.{h}.GABA', 'GPI', 250, 'gpi', doc='globo pálido interno (salida motora)')
    G.pob('gb.snr.{h}.GABA', 'SNR', 350, 'substantia_nigra', doc='sustancia negra reticulada (salida oculomotora y asociativa)')
    G.pob('gb.stn.{h}.glu', 'STN', 250, 'subthalamic', doc='núcleo subtalámico')
    G.pob('gb.snc.{h}.DA', 'DA', 250, 'substantia_nigra', doc='sustancia negra compacta (A9): vía nigroestriatal')
    G.pob('gb.vta.{h}.DA', 'DA', 200, 'vta', doc='área tegmental ventral (A10): vías mesolímbica y mesocortical')
    G.pob('gb.vta.{h}.GABA', 'GABA_VTA', 100, 'vta', doc='interneuronas GABA del ATV')
    G.pob('gb.vp.{h}.GABA', 'VP', 250, 'basal_forebrain', mni=(-13, 2, -9), doc='pálido ventral (salida límbica)')
    # ---------------- formación hipocampal (alocorteza) ----------------
    hip = dict(division='corteza')
    G.pob('hip.dg.{h}.granulo', 'GRANULO_DG', 2400, 'hippocampus', mni=(-28, -16, -20), doc='giro dentado: separación de patrones', **hip)
    G.pob('hip.dg.{h}.int', 'GABA', 200, 'hippocampus', mni=(-28, -16, -20), doc='interneuronas del hilio', **hip)
    G.pob('hip.ca3.{h}.pir', 'CA3', 1100, 'hippocampus', mni=(-27, -16, -18), doc='CA3: red recurrente (completado de patrones)', **hip)
    G.pob('hip.ca3.{h}.int', 'GABA', 150, 'hippocampus', mni=(-27, -16, -18), doc='interneuronas de CA3', **hip)
    G.pob('hip.ca1.{h}.pir', 'CA1', 1700, 'hippocampus', mni=(-29, -21, -19), doc='CA1: comparador y salida', **hip)
    G.pob('hip.ca1.{h}.int', 'GABA', 200, 'hippocampus', mni=(-29, -21, -19), doc='interneuronas de CA1', **hip)
    G.pob('hip.sub.{h}.pir', 'SUB', 650, 'hippocampus', mni=(-22, -23, -19), doc='subículo: salida hacia fórnix y corteza', **hip)
    # ---------------- sistema olfatorio ----------------
    G.pob('olf.bulbo.{h}.mitral', 'MITRAL', 400, 'olfactory_bulb', forma='columna',
          grupos=[f'g{i:02d}' for i in range(1, 17)], doc='células mitrales, un grupo por glomérulo')
    G.pob('olf.bulbo.{h}.granulo', 'GRANULO_OB', 800, 'olfactory_bulb', doc='interneuronas del bulbo (inhibición lateral)')
    G.pob('olf.piriforme.{h}.pir', 'PIR_IT', 1600, 'piriform', doc='corteza piriforme: piramidales (sin relevo talámico)', division='corteza')
    G.pob('olf.piriforme.{h}.int', 'PV', 400, 'piriform', doc='corteza piriforme: interneuronas', division='corteza')
    # ---------------- amígdala ----------------
    G.pob('amg.bla.{h}.pir', 'PIR_AMG', 1200, 'amygdala', mni=(-26, -3, -24), doc='complejo basolateral: aprendizaje emocional')
    G.pob('amg.bla.{h}.int', 'GABA', 300, 'amygdala', mni=(-26, -3, -24), doc='interneuronas basolaterales')
    G.pob('amg.cel.{h}.GABA', 'GABA_AMG', 200, 'amygdala', mni=(-22, -5, -14), doc='central lateral (puerta de la salida)')
    G.pob('amg.cem.{h}.GABA', 'GABA_CEM', 200, 'amygdala', mni=(-22, -5, -14), doc='central medial: salida a hipotálamo y tronco')
    G.pob('amg.itc.{h}.GABA', 'GABA_AMG', 100, 'amygdala', doc='células intercaladas (extinción)')
    G.pob('amg.come.{h}.glu', 'GLU', 300, 'amygdala', doc='núcleos cortical y medial (amígdala olfatoria)')
    # ---------------- claustro ----------------
    G.pob('cla.claustro.{h}.pir', 'GLU', 320, 'claustrum', doc='claustro: proyección cortical difusa')
    G.pob('cla.claustro.{h}.int', 'GABA', 80, 'claustrum', doc='claustro: interneuronas')
    # ---------------- prosencéfalo basal, septum, BNST ----------------
    G.pob('prb.ch4.{h}.ACh', 'ACH_PB', 200, 'basal_forebrain', **INTERRUPTOR, doc='núcleo basal de Meynert (Ch4): acetilcolina a neocorteza y amígdala')
    G.pob('prb.ch4.{h}.GABA', 'GABA_T', 150, 'basal_forebrain', doc='neuronas GABA del prosencéfalo basal')
    G.pob('prb.septum.{h}.ACh', 'ACH_PB', 120, 'septum', doc='septum medial / banda diagonal (Ch1-Ch3): acetilcolina al hipocampo')
    G.pob('prb.septum.{h}.GABA', 'GABA_T', 120, 'septum', doc='septum medial GABA: marcapasos del ritmo theta')
    G.pob('prb.septum.{h}.lateral', 'GABA', 200, 'septum', doc='septum lateral: relevo hipocampo -> hipotálamo')
    G.pob('prb.bnst.{h}.GABA', 'GABA', 200, 'basal_forebrain', mni=(-6, 1, -3), doc='núcleo del lecho de la estría terminal')
    # ---------------- habénula y relevos mesencefálicos asociados ----------------
    G.pob('epi.habenula.{h}.lateral', 'GLU_T', 120, 'habenula', doc='habénula lateral: señal de «peor de lo esperado»')
    G.pob('epi.habenula.{h}.medial', 'GLU_T', 80, 'habenula', doc='habénula medial')
    G.pob('mes.rmtg.{h}.GABA', 'GABA_VTA', 80, 'vta', mni=(-2, -26, -20), doc='núcleo tegmental rostromedial: freno GABA de la dopamina')
    G.pob('mes.ipn.M.GABA', 'GABA', 80, 'midbrain', mni=(0, -22, -20), doc='núcleo interpeduncular')
    # ---------------- hipotálamo ----------------
    G.pob('hpt.scn.{h}.GABA', 'SCN', 80, 'hypothalamus', doc='núcleo supraquiasmático (reloj circadiano)')
    G.pob('hpt.vlpo.{h}.GABA', 'VLPO', 80, 'hypothalamus', **INTERRUPTOR, doc='preóptico ventrolateral (interruptor del sueño)')
    G.pob('hpt.mnpo.{h}.glu', 'GLU', 80, 'hypothalamus', doc='preóptico mediano: integrador osmótico y térmico')
    G.pob('hpt.mpo.{h}.GABA', 'GABA', 60, 'hypothalamus', tasa=15.0, homeostasis=TERMOSTATO,
          doc='preóptico medial: neuronas sensibles al calor (tónicas a 37 °C: frenan la termogénesis)')
    G.pob('hpt.mpo.{h}.glu', 'GLU', 40, 'hypothalamus', tasa=3.0, homeostasis=TERMOSTATO,
          doc='preóptico medial: neuronas sensibles al calor que ordenan perder calor (sudoración)')
    # necesidad social (Liu 2025): unas neuronas preópticas se activan con el aislamiento y empujan a
    # buscar a los demás; el contacto con otros las calma.  Homeostasis lenta, como la termorregulación:
    # una soledad dura horas y no debe dejar de notarse en un minuto.
    G.pob('hpt.mpo.{h}.social', 'SOCIAL', 40, 'hypothalamus', homeostasis=LENTA,
          doc='preóptico medial: neuronas de la necesidad social (tónicas en soledad)')
    G.pob('hpt.mpo.{h}.compania', 'GABA_SOC', 40, 'hypothalamus', homeostasis=LENTA,
          doc='preóptico medial: neuronas de la compañía (las enciende el contacto; frenan la necesidad social)')
    G.pob('hpt.pvn.{h}.preauto', 'GLU', 80, 'hypothalamus', doc='paraventricular: neuronas preautonómicas')
    G.pob('hpt.arc.{h}.AgRP', 'AGRP', 80, 'hypothalamus', doc='arcuato: AgRP/NPY (hambre)')
    G.pob('hpt.arc.{h}.POMC', 'GLU', 80, 'hypothalamus', doc='arcuato: POMC (saciedad; beta-endorfina)')
    G.pob('hpt.vmh.{h}.glu', 'GLU', 150, 'hypothalamus', doc='ventromedial (saciedad, conducta defensiva)')
    G.pob('hpt.dmh.{h}.glu', 'GLU', 120, 'hypothalamus', homeostasis=TERMOSTATO, doc='dorsomedial (estrés, termogénesis, ritmo)')
    G.pob('hpt.lh.{h}.ORX', 'ORX', 100, 'hypothalamus', **INTERRUPTOR, doc='hipotálamo lateral: orexina')
    G.pob('hpt.lh.{h}.MCH', 'GABA', 80, 'hypothalamus', doc='hipotálamo lateral: MCH (promueve el sueño)')
    G.pob('hpt.lh.{h}.glu', 'GLU', 200, 'hypothalamus', doc='hipotálamo lateral: neuronas glutamatérgicas (recompensa, alimentación)')
    G.pob('hpt.tmn.{h}.HIS', 'HIS', 100, 'hypothalamus', **INTERRUPTOR, doc='tuberomamilar: histamina')
    G.pob('hpt.mamilar.{h}.glu', 'GLU', 300, 'mammillary', doc='cuerpos mamilares (circuito de Papez)')


# ===========================================================================
def conexiones(G):
    _talamo(G)
    _ganglios_basales(G)
    _hipocampo(G)
    _olfato(G)
    _amigdala(G)
    _claustro_y_prosencefalo_basal(G)
    _hipotalamo(G)


def _talamo(G):
    sec = sectores_trn()
    areas_de = {nuc: [] for nuc in NUCLEOS}
    for area, lista in TALAMO_DE.items():
        for nuc, k, dint in lista:
            areas_de[nuc].append((area, k))
            via = 'optic_radiation' if nuc == 'lgn' else 'thalamic_radiation'
            o = 'tal.' + nuc + '.{h}.TC'
            a = 'ctx.' + area + '.{h}.'
            kw = dict(via=via, sigma=0.12)
            if dint:
                kw['d'] = dint
            if granular(area):
                G.con(o, a + 'L4', k, w=0.10, **kw)
                G.con(o, a + 'L23_IT', k * 0.25, **kw)
            else:
                G.con(o, a + 'L23_IT', k * 0.7, w=0.08, **kw)
                G.con(o, a + 'L5_IT', k * 0.4, w=0.08, **kw)
            G.con(o, a + 'PV', k * 0.2, w=0.05, **kw)       # inhibición anterógrada
            G.con(o, a + 'L6_CT', k * 0.25, **kw)
            G.con(o, a + 'L5_ET', k * 0.2, **kw)
    for nuc in NUCLEOS:
        tc = 'tal.' + nuc + '.{h}.TC'
        s = sec[nuc]
        # colaterales al reticular y retroinhibición por sectores
        G.con(tc, 'tal.trn.{h}.TRN', 8, d=s, sigma=0.2, via='tálamo-reticular')
        G.con('tal.trn.{h}.TRN', tc, 10, o=s, sigma=0.25, regla='inh', w=0.15, via='retículo-talámica')
        total = float(sum(k for _, k in areas_de[nuc])) or 1.0
        for area, k in areas_de[nuc]:
            f = k / total
            a = 'ctx.' + area + '.{h}.'
            # L6 corticotalámica: moduladora, al relevo y a su sector reticular
            G.con(a + 'L6_CT', tc, 12 * f, w=0.04, sigma=0.15, via='thalamic_radiation')
            G.con(a + 'L6_CT', 'tal.trn.{h}.TRN', 5 * f, d=s, w=0.05, sigma=0.2, via='thalamic_radiation')
            if nuc in ORDEN_SUPERIOR:
                # L5 ET: entrada conductora de los relevos de orden superior
                G.con(a + 'L5_ET', tc, 6 * f, w=0.10, sigma=0.15, via='internal_capsule')
    # difusa intralaminar -> corteza (activación) y estriado
    for area in AREAS:
        a = 'ctx.' + area + '.{h}.'
        G.con('tal.il.{h}.TC', a + 'L5_IT', 1.5, sigma=1.0, via='thalamic_radiation')
        G.con('tal.il.{h}.TC', a + 'LAMP5', 2, sigma=1.0, w=0.08, via='thalamic_radiation')
    for est in ('caudate', 'putamen', 'accumbens'):
        e = 'gb.' + est + '.{h}.'
        G.con('tal.il.{h}.TC', e + 'dMSN', 5, sigma=0.5, via='tálamo-estriatal')
        G.con('tal.il.{h}.TC', e + 'iMSN', 5, sigma=0.5, via='tálamo-estriatal')
        G.con('tal.il.{h}.TC', e + 'FSI', 4, sigma=0.5, w=0.08, via='tálamo-estriatal')
        G.con('tal.il.{h}.TC', e + 'ChI', 4, sigma=0.5, regla='fija', w=0.06, via='tálamo-estriatal')
    # salida de los ganglios basales sobre el tálamo (desinhibición)
    G.con('gb.gpi.{h}.GABA', 'tal.va.{h}.TC', 10, regla='fija', w=W_INH, via='asa lenticular')
    G.con('gb.gpi.{h}.GABA', 'tal.vl.{h}.TC', 6, regla='fija', w=W_INH, via='asa lenticular')
    G.con('gb.gpi.{h}.GABA', 'tal.il.{h}.TC', 5, regla='fija', w=W_INH, via='asa lenticular')
    G.con('gb.snr.{h}.GABA', 'tal.va.{h}.TC', 8, regla='fija', w=W_INH, via='nigrotalámica')
    G.con('gb.snr.{h}.GABA', 'tal.md.{h}.TC', 6, regla='fija', w=W_INH, via='nigrotalámica')
    G.con('gb.vp.{h}.GABA', 'tal.md.{h}.TC', 8, regla='fija', w=W_INH, via='palidotalámica ventral')
    # circuito de Papez
    G.con('hpt.mamilar.{h}.glu', 'tal.an.{h}.TC', 10, regla='fija', w=W_REL, via='tracto mamilotalámico')
    G.con('hip.sub.{h}.pir', 'tal.an.{h}.TC', 5, via='fornix')
    # línea media: nexo hipocampo - prefrontal
    G.con('hip.sub.{h}.pir', 'tal.lm.{h}.TC', 4, via='fornix')
    G.con('tal.lm.{h}.TC', 'hip.ca1.{h}.pir', 3, sigma=1.0, via='tálamo-hipocampal')
    G.con('tal.lm.{h}.TC', 'hip.sub.{h}.pir', 3, sigma=1.0, via='tálamo-hipocampal')
    G.con('tal.lm.{h}.TC', 'gb.accumbens.{h}.dMSN', 3, sigma=1.0)
    G.con('tal.lm.{h}.TC', 'gb.accumbens.{h}.iMSN', 3, sigma=1.0)
    G.con('tal.lm.{h}.TC', 'amg.bla.{h}.pir', 3, sigma=1.0)
    G.con('amg.bla.{h}.pir', 'tal.md.{h}.TC', 5, sigma=1.0, via='amígdalo-talámica')
    G.con('olf.piriforme.{h}.pir', 'tal.md.{h}.TC', 3, sigma=1.0)
    G.con('prb.ch4.{h}.GABA', 'tal.trn.{h}.TRN', 3, sigma=1.0, regla='fija', w=0.08)


def _ganglios_basales(G):
    # ---- entrada cortical (regla de tres factores: elegibilidad x dopamina)
    for area, est, dint, k in ESTRIADO_DE:
        a = 'ctx.' + area + '.{h}.'
        e = 'gb.' + est + '.{h}.'
        kw = dict(sigma=0.2, via='corticoestriatal')
        if dint:
            kw['d'] = dint
        for msn in ('dMSN', 'iMSN'):
            G.con(a + 'L5_IT', e + msn, k, regla='da', **kw)
            G.con(a + 'L5_ET', e + msn, k * 0.4, regla='da', **kw)
            G.con('ctx.' + area + '.{c}.L5_IT', e + msn, k * 0.25, regla='da',
                  sigma=0.2, via='corticoestriatal (callosa)', **({'d': dint} if dint else {}))
        G.con(a + 'L5_IT', e + 'FSI', k * 0.5, w=0.08, **kw)
    for est in ('caudate', 'putamen', 'accumbens'):
        e = 'gb.' + est + '.{h}.'
        G.con(e + 'FSI', e + 'dMSN', 8, regla='fija', w=0.12, sigma=0.3, via='local')
        G.con(e + 'FSI', e + 'iMSN', 8, regla='fija', w=0.12, sigma=0.3, via='local')
        for a_, b_ in (('dMSN', 'dMSN'), ('dMSN', 'iMSN'), ('iMSN', 'dMSN'), ('iMSN', 'iMSN')):
            G.con(e + a_, e + b_, 4, regla='fija', w=0.03, sigma=0.2, via='local')
    # ---- vía directa: estriado -| GPi / SNr
    G.con('gb.putamen.{h}.dMSN', 'gb.gpi.{h}.GABA', 30, regla='fija', w=0.10, via='vía directa')
    G.con('gb.caudate.{h}.dMSN', 'gb.snr.{h}.GABA', 30, regla='fija', w=0.10, via='vía directa')
    G.con('gb.caudate.{h}.dMSN', 'gb.gpi.{h}.GABA', 8, regla='fija', w=0.10, via='vía directa')
    G.con('gb.accumbens.{h}.dMSN', 'gb.vp.{h}.GABA', 20, regla='fija', w=0.10, via='vía directa ventral')
    G.con('gb.accumbens.{h}.dMSN', 'gb.snr.{h}.GABA', 8, regla='fija', w=0.10, via='vía directa ventral')
    # ---- vía indirecta: estriado -| GPe -| STN -> GPi / SNr
    G.con('gb.putamen.{h}.iMSN', 'gb.gpe.{h}.GABA', 20, regla='fija', w=0.10, via='vía indirecta')
    G.con('gb.caudate.{h}.iMSN', 'gb.gpe.{h}.GABA', 15, regla='fija', w=0.10, via='vía indirecta')
    G.con('gb.accumbens.{h}.iMSN', 'gb.vp.{h}.GABA', 20, regla='fija', w=0.10, via='vía indirecta ventral')
    G.con('gb.gpe.{h}.GABA', 'gb.stn.{h}.glu', 10, regla='fija', w=0.10, via='vía indirecta')
    G.con('gb.gpe.{h}.GABA', 'gb.gpi.{h}.GABA', 8, regla='fija', w=0.08, via='vía indirecta')
    G.con('gb.gpe.{h}.GABA', 'gb.snr.{h}.GABA', 6, regla='fija', w=0.08, via='vía indirecta')
    G.con('gb.gpe.{h}.GABA', 'gb.gpe.{h}.GABA', 5, regla='fija', w=0.06, sigma=1.0, via='local')
    for est in ('caudate', 'putamen'):
        G.con('gb.gpe.{h}.GABA', 'gb.' + est + '.{h}.FSI', 3, regla='fija', w=0.08, sigma=1.0)
    G.con('gb.stn.{h}.glu', 'gb.gpi.{h}.GABA', 10, regla='fija', w=0.05, sigma=0.5, via='subtálamo-palidal')
    G.con('gb.stn.{h}.glu', 'gb.snr.{h}.GABA', 10, regla='fija', w=0.05, sigma=0.5, via='subtálamo-nigral')
    G.con('gb.stn.{h}.glu', 'gb.gpe.{h}.GABA', 8, regla='fija', w=0.05, sigma=0.5, via='subtálamo-palidal')
    G.con('gb.stn.{h}.glu', 'gb.snc.{h}.DA', 3, regla='fija', w=0.05, sigma=1.0)
    G.con('gb.vp.{h}.GABA', 'gb.stn.{h}.glu', 3, regla='fija', w=0.08, sigma=1.0)
    # ---- vía hiperdirecta: corteza -> STN
    for area, k in HIPERDIRECTA:
        lat = {'I': 0.8, 'D': 1.3} if area == 'broca' else None    # freno motor lateralizado a la derecha
        G.con('ctx.' + area + '.{h}.L5_ET', 'gb.stn.{h}.glu', k, w=0.08, sigma=0.3,
              via='vía hiperdirecta', lat=lat)
    # ---- salidas no talámicas
    G.con('gb.snr.{h}.GABA', 'mes.cs.{h}.profundo', 8, regla='fija', w=W_INH, sigma=0.5, via='nigrotectal')
    G.con('gb.snr.{h}.GABA', 'mes.ppn.{h}.glu', 5, regla='fija', w=W_INH, sigma=1.0)
    G.con('gb.snr.{h}.GABA', 'mes.ppn.{h}.ACh', 4, regla='fija', w=W_INH, sigma=1.0)
    G.con('gb.gpi.{h}.GABA', 'mes.ppn.{h}.glu', 3, regla='fija', w=W_INH, sigma=1.0)
    # ---- aferencias de las neuronas dopaminérgicas
    G.con('mes.ppn.{h}.glu', 'gb.snc.{h}.DA', 6, regla='fija', w=0.10, sigma=1.0, via='pedunculopontino-nigral')
    G.con('mes.ppn.{h}.glu', 'gb.vta.{h}.DA', 6, regla='fija', w=0.10, sigma=1.0, via='pedunculopontino-tegmental')
    G.con('hpt.lh.{h}.glu', 'gb.vta.{h}.DA', 5, regla='fija', w=0.10, sigma=1.0, via='haz prosencefálico medial')
    G.con('mes.cs.{h}.profundo', 'gb.snc.{h}.DA', 4, regla='fija', w=0.08, sigma=1.0, via='tectonigral')
    G.con('pon.pb.{h}.glu', 'gb.vta.{h}.GABA', 4, regla='fija', w=0.08, sigma=1.0,
          via='parabraquial -> ATV (señal aversiva; abreviada)')
    for area in ('vmpfc', 'acc', 'ofc'):
        G.con('ctx.' + area + '.{h}.L5_ET', 'gb.vta.{h}.DA', 1.5, sigma=1.0, via='haz prosencefálico medial')
        G.con('ctx.' + area + '.{h}.L5_ET', 'gb.vta.{h}.GABA', 1.5, sigma=1.0, via='haz prosencefálico medial')
    G.con('gb.caudate.{h}.dMSN', 'gb.snc.{h}.DA', 6, regla='fija', w=0.08, sigma=1.0, via='estriatonigral')
    G.con('gb.putamen.{h}.dMSN', 'gb.snc.{h}.DA', 6, regla='fija', w=0.08, sigma=1.0, via='estriatonigral')
    G.con('gb.accumbens.{h}.dMSN', 'gb.vta.{h}.DA', 6, regla='fija', w=0.08, sigma=1.0)
    G.con('gb.accumbens.{h}.dMSN', 'gb.vta.{h}.GABA', 8, regla='fija', w=0.08, sigma=1.0)
    G.con('gb.vta.{h}.GABA', 'gb.vta.{h}.DA', 10, regla='fija', w=0.10, sigma=1.0, via='local')
    G.con('gb.snr.{h}.GABA', 'gb.snc.{h}.DA', 3, regla='fija', w=0.08, sigma=1.0, via='local')
    G.con('gb.vp.{h}.GABA', 'gb.vta.{h}.DA', 6, regla='fija', w=0.08, sigma=1.0)
    G.con('mes.rmtg.{h}.GABA', 'gb.vta.{h}.DA', 10, regla='fija', w=0.14, sigma=1.0, via='freno de la dopamina')
    G.con('mes.rmtg.{h}.GABA', 'gb.snc.{h}.DA', 8, regla='fija', w=0.14, sigma=1.0, via='freno de la dopamina')
    # ---- habénula: «peor de lo esperado» -> pausa dopaminérgica
    G.con('epi.habenula.{h}.lateral', 'mes.rmtg.{h}.GABA', 10, regla='fija', w=0.10, sigma=1.0, via='fascículo retroflexo')
    G.con('epi.habenula.{h}.lateral', 'gb.vta.{h}.GABA', 4, regla='fija', w=0.08, sigma=1.0, via='fascículo retroflexo')
    G.con('epi.habenula.{h}.lateral', 'mes.rafe_dorsal.M.5HT', 3, regla='fija', w=0.06, sigma=1.0, via='fascículo retroflexo')
    G.con('epi.habenula.{h}.lateral', 'mes.rafe_mediano.M.5HT', 2, regla='fija', w=0.06, sigma=1.0, via='fascículo retroflexo')
    G.con('mes.rmtg.{h}.GABA', 'mes.rafe_dorsal.M.5HT', 4, regla='fija', w=0.10, sigma=1.0)
    G.con('hpt.lh.{h}.glu', 'epi.habenula.{h}.lateral', 6, regla='fija', w=0.08, sigma=1.0, via='estría medular')
    G.con('pon.pb.{h}.glu', 'epi.habenula.{h}.lateral', 4, regla='fija', w=0.10, sigma=1.0, via='dolor -> habénula')
    G.con('mes.pag.{h}.glu', 'epi.habenula.{h}.lateral', 3, regla='fija', w=0.10, sigma=1.0, via='dolor -> habénula')
    for area in ('acc', 'vmpfc'):
        G.con('ctx.' + area + '.{h}.L5_ET', 'epi.habenula.{h}.lateral', 1.5, sigma=1.0, via='estría medular')
    G.con('prb.septum.{h}.lateral', 'epi.habenula.{h}.medial', 4, regla='fija', w=0.08, sigma=1.0, via='estría medular')
    G.con('epi.habenula.{h}.medial', 'mes.ipn.M.GABA', 8, regla='fija', w=0.08, sigma=1.0, via='fascículo retroflexo')
    G.con('mes.ipn.M.GABA', 'mes.rafe_mediano.M.5HT', 4, regla='fija', w=0.10, sigma=1.0)


def _hipocampo(G):
    ec = 'ctx.entorhinal.{h}.'
    rap = dict(eta=0.3)                       # plasticidad hebbiana rápida
    # ---- vía perforante y circuito trisináptico
    G.con(ec + 'L23_IT', 'hip.dg.{h}.granulo', 10, sigma=0.3, via='vía perforante', eta=0.2)
    G.con(ec + 'L23_IT', 'hip.ca3.{h}.pir', 6, sigma=0.3, via='vía perforante', eta=0.2)
    G.con(ec + 'L23_IT', 'hip.ca1.{h}.pir', 8, sigma=0.3, via='vía temporoamónica', eta=0.2)
    G.con(ec + 'L23_IT', 'hip.dg.{h}.int', 4, sigma=0.5, w=0.08, via='vía perforante')
    G.con(ec + 'L23_IT', 'hip.ca1.{h}.int', 4, sigma=0.5, w=0.08, via='vía temporoamónica')
    G.con('hip.dg.{h}.granulo', 'hip.ca3.{h}.pir', 3, regla='fija', w=0.16, sigma=0.15, via='fibras musgosas')
    G.con('hip.dg.{h}.granulo', 'hip.dg.{h}.int', 6, sigma=0.5, w=0.08, via='local')
    G.con('hip.dg.{h}.granulo', 'hip.ca3.{h}.int', 4, sigma=0.3, w=0.08, via='fibras musgosas')
    G.con('hip.dg.{h}.int', 'hip.dg.{h}.granulo', 10, regla='inh', w=0.18, sigma=0.5, via='local')
    G.con('hip.ca3.{h}.pir', 'hip.ca3.{h}.pir', 20, sigma=1.0, via='colaterales recurrentes', **rap)
    G.con('hip.ca3.{h}.pir', 'hip.ca1.{h}.pir', 20, sigma=0.3, via='colaterales de Schaffer', **rap)
    G.con('hip.ca3.{h}.pir', 'hip.ca3.{h}.int', 8, sigma=0.5, w=0.08, via='local')
    G.con('hip.ca3.{h}.pir', 'hip.ca1.{h}.int', 6, sigma=0.5, w=0.08, via='colaterales de Schaffer')
    G.con('hip.ca3.{h}.int', 'hip.ca3.{h}.pir', 12, regla='inh', w=0.18, sigma=0.5, via='local')
    G.con('hip.ca3.{h}.pir', 'hip.ca3.{c}.pir', 4, sigma=1.0, via='comisura del fórnix', **rap)
    G.con('hip.ca3.{h}.pir', 'hip.ca1.{c}.pir', 3, sigma=0.5, via='comisura del fórnix', **rap)
    G.con('hip.ca1.{h}.pir', 'hip.sub.{h}.pir', 15, sigma=0.3, via='CA1-subículo')
    G.con('hip.ca1.{h}.pir', 'hip.ca1.{h}.int', 8, sigma=0.5, w=0.08, via='local')
    G.con('hip.ca1.{h}.int', 'hip.ca1.{h}.pir', 12, regla='inh', w=0.18, sigma=0.5, via='local')
    # ---- componente lento (NMDA) de las vías de avance: entorrinal -> giro dentado / CA3 / CA1 y CA3 -> CA1 -> subículo
    # Con solo sus sinapsis rápidas (5 ms) estas células disparan cuando varias aferencias coinciden en pocos
    # milisegundos: leen las salvas síncronas de la entorrinal, pero no un aumento sostenido de su tasa (los
    # impulsos sueltos no coinciden), y la inhibición anticipada, que sí sigue a cada impulso, lo cancela.
    # El receptor NMDA (100 ms, dependiente del voltaje) suma la actividad de la aferencia en el tiempo y deja
    # pasar esa tasa de un eslabón al siguiente.  La base de conocimiento lo sitúa en la vía perforante y en
    # las colaterales de Schaffer (02-celular/06, LTP dependiente de NMDA); extenderlo a la vía temporoamónica
    # y a CA1 -> subículo, y dejar sin él las fibras musgosas y la red recurrente de CA3, es una decisión del
    # modelo.  Peso fijo: lo que aprende es el componente rápido.  Los contactos se reparten para que cada
    # célula reciba en reposo unos 20-30 impulsos lentos por segundo (CA1, la mitad por cada una de sus dos
    # entradas); con más, la cadena deja de seguir a la entorrinal y la amplifica, y el reposo se vuelve
    # biestable.  Contactos y W_LENTA son valores elegidos, no medidos, y hay poco margen: con W_LENTA = 0,30
    # la red de 8 millones maduró con el hipocampo biestable y, al congelar la homeostasis, se durmió (el
    # subículo excita, por los cuerpos mamilares y la formación reticular, a los núcleos de la vigilia).
    lenta = dict(canal='nmda', regla='fija', w=W_LENTA)
    G.con(ec + 'L23_IT', 'hip.dg.{h}.granulo', 10, sigma=0.3, via='vía perforante', **lenta)
    G.con(ec + 'L23_IT', 'hip.ca3.{h}.pir', 6, sigma=0.3, via='vía perforante', **lenta)
    G.con(ec + 'L23_IT', 'hip.ca1.{h}.pir', 4, sigma=0.3, via='vía temporoamónica', **lenta)
    G.con('hip.ca3.{h}.pir', 'hip.ca1.{h}.pir', 6, sigma=0.3, via='colaterales de Schaffer', **lenta)
    G.con('hip.ca3.{h}.pir', 'hip.ca1.{c}.pir', 2, sigma=0.5, via='comisura del fórnix', **lenta)
    G.con('hip.ca1.{h}.pir', 'hip.sub.{h}.pir', 12, sigma=0.3, via='CA1-subículo', **lenta)
    # ---- retorno a la corteza entorrinal y salida
    G.con('hip.ca1.{h}.pir', ec + 'L5_IT', 8, sigma=0.3, via='CA1-entorrinal')
    G.con('hip.ca1.{h}.pir', ec + 'L6_CT', 3, sigma=0.3, via='CA1-entorrinal')
    G.con('hip.sub.{h}.pir', ec + 'L5_IT', 6, sigma=0.3, via='subículo-entorrinal')
    G.con('hip.sub.{h}.pir', 'hpt.mamilar.{h}.glu', 10, regla='fija', w=0.10, sigma=0.5, via='fornix')
    G.con('hip.sub.{h}.pir', 'gb.accumbens.{h}.dMSN', 8, regla='da', sigma=1.0, via='fornix')
    G.con('hip.sub.{h}.pir', 'gb.accumbens.{h}.iMSN', 8, regla='da', sigma=1.0, via='fornix')
    G.con('hip.sub.{h}.pir', 'ctx.vmpfc.{h}.L5_IT', 3, sigma=1.0, via='hipocampo-prefrontal')
    G.con('hip.ca1.{h}.pir', 'ctx.vmpfc.{h}.L23_IT', 3, sigma=1.0, via='hipocampo-prefrontal')
    G.con('hip.sub.{h}.pir', 'ctx.retrosplenial.{h}.L23_IT', 3, sigma=1.0, via='cingulum')
    G.con('hip.sub.{h}.pir', 'hpt.vmh.{h}.glu', 2, sigma=1.0, via='fornix')
    G.con('hip.sub.{h}.pir', 'prb.bnst.{h}.GABA', 3, sigma=1.0, via='fornix')
    G.con('hip.ca3.{h}.pir', 'prb.septum.{h}.lateral', 6, sigma=1.0, via='fornix')
    G.con('hip.ca1.{h}.pir', 'prb.septum.{h}.lateral', 4, sigma=1.0, via='fornix')
    G.con('hip.sub.{h}.pir', 'prb.septum.{h}.lateral', 4, sigma=1.0, via='fornix')
    # ---- septum medial: marcapasos theta sobre las interneuronas
    for it in ('dg', 'ca3', 'ca1'):
        G.con('prb.septum.{h}.GABA', 'hip.' + it + '.{h}.int', 6, regla='fija', w=0.10, sigma=1.0, via='fornix (septohipocampal)')
    G.con('hpt.mamilar.{h}.glu', 'prb.septum.{h}.GABA', 3, regla='fija', w=0.06, sigma=1.0)
    G.con('prb.septum.{h}.lateral', 'prb.septum.{h}.GABA', 3, regla='fija', w=0.08, sigma=1.0, via='local')
    # ---- amígdala <-> hipocampo
    G.con('amg.bla.{h}.pir', 'hip.ca1.{h}.pir', 3, sigma=1.0)
    G.con('amg.bla.{h}.pir', ec + 'L23_IT', 3, sigma=1.0)
    G.con('hip.ca1.{h}.pir', 'amg.bla.{h}.pir', 3, sigma=1.0)
    G.con('hip.sub.{h}.pir', 'amg.bla.{h}.pir', 2, sigma=1.0)


def _olfato(G):
    # glomérulo: cada clase de receptor converge en su grupo de mitrales
    G.con('ent.olfato.{h}.orn', 'olf.bulbo.{h}.mitral', 10, regla='fija', w=0.10, sigma=0.01, via='cn1')
    G.con('ent.olfato.{h}.orn', 'olf.bulbo.{h}.granulo', 4, regla='fija', w=0.06, sigma=0.1, via='cn1')
    G.con('olf.bulbo.{h}.mitral', 'olf.bulbo.{h}.granulo', 10, sigma=0.25, w=0.08, via='sinapsis dendrodendrítica')
    G.con('olf.bulbo.{h}.granulo', 'olf.bulbo.{h}.mitral', 12, regla='inh', w=0.18, sigma=0.25, via='sinapsis dendrodendrítica')
    # tracto olfatorio lateral: sin topografía y sin relevo talámico
    # (vías conductoras: mismo peso que las proyecciones ascendentes entre áreas corticales)
    tol = dict(sigma=1.0, via='tracto olfatorio lateral')
    G.con('olf.bulbo.{h}.mitral', 'olf.piriforme.{h}.pir', 10, w=0.14, **tol)
    G.con('olf.bulbo.{h}.mitral', 'olf.piriforme.{h}.int', 5, w=0.08, **tol)
    G.con('olf.bulbo.{h}.mitral', 'amg.come.{h}.glu', 6, **tol)
    G.con('olf.bulbo.{h}.mitral', 'ctx.entorhinal.{h}.L23_IT', 6, w=0.14, **tol)
    G.con('olf.bulbo.{h}.mitral', 'gb.accumbens.{h}.dMSN', 2, regla='da', **tol)
    G.con('olf.bulbo.{h}.mitral', 'gb.accumbens.{h}.iMSN', 2, regla='da', **tol)
    G.con('olf.piriforme.{h}.pir', 'olf.piriforme.{h}.pir', 15, sigma=1.0, via='local')
    G.con('olf.piriforme.{h}.pir', 'olf.piriforme.{h}.int', 8, sigma=1.0, w=0.08, via='local')
    G.con('olf.piriforme.{h}.int', 'olf.piriforme.{h}.pir', 12, regla='inh', w=0.18, sigma=1.0, via='local')
    G.con('olf.piriforme.{h}.pir', 'olf.piriforme.{c}.pir', 3, sigma=1.0, via='anterior_commissure')
    G.con('olf.piriforme.{h}.pir', 'ctx.ofc.{h}.L23_IT', 8, sigma=1.0, w=0.14, via='piriforme-orbitofrontal')
    G.con('olf.piriforme.{h}.pir', 'ctx.insula_ant.{h}.L23_IT', 3, sigma=1.0)
    G.con('olf.piriforme.{h}.pir', 'ctx.entorhinal.{h}.L23_IT', 8, sigma=1.0, w=0.14)
    G.con('olf.piriforme.{h}.pir', 'amg.bla.{h}.pir', 3, sigma=1.0)
    G.con('olf.piriforme.{h}.pir', 'amg.come.{h}.glu', 4, sigma=1.0)
    G.con('olf.piriforme.{h}.pir', 'olf.bulbo.{h}.granulo', 4, sigma=1.0, via='fibras centrífugas')


def _amigdala(G):
    bla = 'amg.bla.{h}.pir'
    # vía «baja» talámica y vía «alta» cortical
    G.con('tal.mgn.{h}.TC', bla, 3, sigma=1.0, via='tálamo-amigdalina')
    G.con('tal.lp.{h}.TC', bla, 2, sigma=1.0, via='tálamo-amigdalina')
    G.con('tal.pulvinar.{h}.TC', bla, 2, sigma=1.0, via='tálamo-amigdalina')
    G.con('tal.il.{h}.TC', bla, 3, sigma=1.0, via='tálamo-amigdalina (dolor)')
    for area, k in AMIGDALA_DE:
        G.con('ctx.' + area + '.{h}.L5_IT', bla, k, sigma=1.0, via='uncinate')
    for area, k in AMIGDALA_A:
        G.con(bla, 'ctx.' + area + '.{h}.L23_IT', k, sigma=1.0, via='uncinate')
        G.con(bla, 'ctx.' + area + '.{h}.L5_IT', k * 0.6, sigma=1.0, via='uncinate')
    G.con(bla, bla, 10, sigma=1.0, via='local')
    G.con(bla, 'amg.bla.{h}.int', 8, sigma=1.0, w=0.08, via='local')
    G.con('amg.bla.{h}.int', bla, 12, regla='inh', w=0.18, sigma=1.0, via='local')
    G.con('ctx.vmpfc.{h}.L5_ET', 'amg.bla.{h}.int', 3, sigma=1.0, w=0.08, via='uncinate')
    # microcircuito de salida: BLA -> CeL -| CeM ; BLA -> ITC -| CeM
    G.con(bla, 'amg.cel.{h}.GABA', 6, sigma=1.0, via='local')
    G.con(bla, 'amg.cem.{h}.GABA', 8, sigma=1.0, via='local')
    G.con(bla, 'amg.itc.{h}.GABA', 6, sigma=1.0, via='local')
    G.con('amg.itc.{h}.GABA', 'amg.cem.{h}.GABA', 10, regla='fija', w=0.12, sigma=1.0, via='local')
    G.con('amg.itc.{h}.GABA', 'amg.cel.{h}.GABA', 4, regla='fija', w=0.10, sigma=1.0, via='local')
    G.con('amg.cel.{h}.GABA', 'amg.cem.{h}.GABA', 10, regla='fija', w=0.12, sigma=1.0, via='local')
    G.con('ctx.vmpfc.{h}.L5_ET', 'amg.itc.{h}.GABA', 6, sigma=1.0, via='uncinate (extinción)')
    G.con('pon.pb.{h}.glu', 'amg.cel.{h}.GABA', 6, regla='fija', w=0.08, sigma=1.0, via='parabraquio-amigdalina')
    G.con('pon.pb.{h}.glu', 'amg.cem.{h}.GABA', 4, regla='fija', w=0.08, sigma=1.0, via='parabraquio-amigdalina')
    G.con('bul.nts.{h}.visceral', 'amg.cel.{h}.GABA', 3, regla='fija', w=0.08, sigma=1.0)
    # otras salidas de la basolateral
    G.con(bla, 'gb.accumbens.{h}.dMSN', 6, regla='da', sigma=1.0, via='amígdalo-estriatal')
    G.con(bla, 'gb.accumbens.{h}.iMSN', 6, regla='da', sigma=1.0, via='amígdalo-estriatal')
    G.con(bla, 'prb.bnst.{h}.GABA', 5, sigma=1.0, via='estría terminal')
    G.con(bla, 'prb.ch4.{h}.ACh', 4, sigma=1.0, via='vía amigdalofugal ventral')
    G.con(bla, 'hpt.lh.{h}.ORX', 2, sigma=1.0, via='vía amigdalofugal ventral')
    # salida de la central medial (GABA): inhibe los frenos de las respuestas defensivas
    G.con('amg.cem.{h}.GABA', 'mes.pag.{h}.GABA', 8, regla='fija', w=W_INH, sigma=1.0, via='vía amigdalofugal ventral')
    G.con('amg.cem.{h}.GABA', 'prb.bnst.{h}.GABA', 5, regla='fija', w=W_INH, sigma=1.0, via='estría terminal')
    G.con('amg.cem.{h}.GABA', 'bul.cvlm.{h}.GABA', 4, regla='fija', w=W_INH, sigma=1.0)
    G.con('amg.cem.{h}.GABA', 'sal.auto.{h}.vago_dorsal', 3, regla='fija', w=0.08, sigma=1.0)
    G.con('amg.cem.{h}.GABA', 'hpt.lh.{h}.MCH', 4, regla='fija', w=W_INH, sigma=1.0)
    # amígdala olfatoria
    G.con('amg.come.{h}.glu', 'hpt.vmh.{h}.glu', 5, sigma=1.0, via='estría terminal')
    G.con('amg.come.{h}.glu', 'hpt.mpo.{h}.GABA', 3, sigma=1.0, via='estría terminal')
    G.con('amg.come.{h}.glu', 'prb.bnst.{h}.GABA', 4, sigma=1.0, via='estría terminal')
    G.con('amg.come.{h}.glu', bla, 3, sigma=1.0, via='local')
    G.con('amg.come.{h}.glu', 'sal.endo.{h}.GnRH', 3, regla='fija', w=0.06, sigma=1.0)


def _claustro_y_prosencefalo_basal(G):
    for area in CLAUSTRO_CON:
        a = 'ctx.' + area + '.{h}.'
        G.con(a + 'L6_CT', 'cla.claustro.{h}.pir', 2, sigma=1.0, via='cápsula extrema / externa')
        G.con('cla.claustro.{h}.pir', a + 'PV', 2, sigma=1.0, w=0.08, via='cápsula extrema / externa')
        G.con('cla.claustro.{h}.pir', a + 'L5_IT', 1.5, sigma=1.0, via='cápsula extrema / externa')
    G.con('cla.claustro.{h}.pir', 'cla.claustro.{h}.int', 6, sigma=1.0, w=0.08, via='local')
    G.con('cla.claustro.{h}.int', 'cla.claustro.{h}.pir', 10, regla='inh', w=0.18, sigma=1.0, via='local')
    # prosencéfalo basal colinérgico (su efecto sale por volumen: genoma/quimica.py)
    for area in ('vmpfc', 'ofc'):
        G.con('ctx.' + area + '.{h}.L5_ET', 'prb.ch4.{h}.ACh', 1.5, sigma=1.0)
    G.con('hpt.lh.{h}.glu', 'prb.ch4.{h}.ACh', 3, sigma=1.0)
    G.con('mes.frm.{h}.glu', 'prb.ch4.{h}.ACh', 3, regla='fija', w=0.06, sigma=1.0, via='sistema reticular activador')
    G.con('mes.frm.{h}.glu', 'prb.ch4.{h}.GABA', 3, regla='fija', w=0.06, sigma=1.0, via='sistema reticular activador')
    G.con('mes.ppn.{h}.glu', 'prb.ch4.{h}.ACh', 3, regla='fija', w=0.06, sigma=1.0)
    G.con('hpt.mamilar.{h}.glu', 'prb.septum.{h}.ACh', 2, regla='fija', w=0.06, sigma=1.0)
    # septum lateral: hipocampo -> hipotálamo y tegmento
    G.con('prb.septum.{h}.lateral', 'hpt.lh.{h}.glu', 4, regla='fija', w=0.10, sigma=1.0, via='haz prosencefálico medial')
    G.con('prb.septum.{h}.lateral', 'hpt.mpo.{h}.GABA', 3, regla='fija', w=0.10, sigma=1.0)
    G.con('prb.septum.{h}.lateral', 'gb.vta.{h}.GABA', 3, regla='fija', w=0.10, sigma=1.0, via='haz prosencefálico medial')
    # BNST: freno del eje del estrés
    G.con('pon.pb.{h}.glu', 'prb.bnst.{h}.GABA', 3, regla='fija', w=0.06, sigma=1.0)
    G.con('prb.bnst.{h}.GABA', 'sal.endo.{h}.CRH', 8, regla='fija', w=0.12, sigma=1.0, via='estría terminal')
    G.con('prb.bnst.{h}.GABA', 'hpt.lh.{h}.glu', 3, regla='fija', w=0.10, sigma=1.0)
    G.con('prb.bnst.{h}.GABA', 'gb.vta.{h}.GABA', 3, regla='fija', w=0.10, sigma=1.0)


def _hipotalamo(G):
    fijo = dict(regla='fija', sigma=1.0)
    hum = 'ent.humoral.M.sensores'

    def sensor(i):                      # subintervalo del grupo i-ésimo de sensores humorales
        return (i / 8.0, (i + 1) / 8.0)
    GRE, LEP, GLUC, OSM, ANG, TEMP = range(6)
    # ---- interruptor sueño-vigilia (VLPO <-> núcleos de la vigilia)
    for dest, k in (('hpt.tmn.{h}.HIS', 10), ('pon.lc.{h}.NA', 8), ('hpt.lh.{h}.ORX', 8),
                    ('mes.ppn.{h}.ACh', 6), ('pon.pb.{h}.glu', 3)):
        G.con('hpt.vlpo.{h}.GABA', dest, k, w=0.14, via='flip-flop sueño-vigilia', **fijo)
    G.con('hpt.vlpo.{h}.GABA', 'mes.rafe_dorsal.M.5HT', 8, w=0.14, via='flip-flop sueño-vigilia', **fijo)
    G.con('hpt.lh.{h}.MCH', 'hpt.lh.{h}.ORX', 4, w=0.10, **fijo)
    G.con('hpt.lh.{h}.MCH', 'hpt.tmn.{h}.HIS', 3, w=0.10, **fijo)
    G.con('hpt.lh.{h}.MCH', 'pon.lc.{h}.NA', 3, w=0.10, **fijo)
    # ---- reloj circadiano: retina -> SCN -| pineal (vía simplificada)
    for lado in ('{h}', '{c}'):
        G.con('ent.retina.{h}.iprgc', 'hpt.scn.' + lado + '.GABA', 6, w=0.12, via='tracto retinohipotalámico', **fijo)
    G.con('hpt.scn.{h}.GABA', 'sal.endo.M.pineal', 8, w=0.15, via='SCN-PVN-simpático-pineal (abreviada)', **fijo)
    G.con('hpt.scn.{h}.GABA', 'hpt.vlpo.{h}.GABA', 4, w=0.10, **fijo)
    G.con('hpt.dmh.{h}.glu', 'hpt.lh.{h}.ORX', 4, w=0.08, **fijo)
    # ---- alimentación: arcuato
    G.con(hum, 'hpt.arc.{h}.AgRP', 6, o=sensor(GRE), w=0.12, via='eminencia media', **fijo)
    G.con(hum, 'hpt.lh.{h}.ORX', 3, o=sensor(GRE), w=0.10, **fijo)
    G.con(hum, 'sal.endo.{h}.GHRH', 4, o=sensor(GRE), w=0.10, **fijo)
    G.con(hum, 'hpt.arc.{h}.POMC', 6, o=sensor(LEP), w=0.12, via='eminencia media', **fijo)
    G.con(hum, 'hpt.arc.{h}.POMC', 3, o=sensor(GLUC), w=0.10, **fijo)
    G.con(hum, 'hpt.vmh.{h}.glu', 4, o=sensor(GLUC), w=0.10, **fijo)
    G.con(hum, 'sal.endo.{h}.somatostatina', 3, o=sensor(GLUC), w=0.10, **fijo)
    G.con('hpt.arc.{h}.AgRP', 'hpt.arc.{h}.POMC', 8, w=W_INH, **fijo)
    G.con('hpt.arc.{h}.AgRP', 'hpt.pvn.{h}.preauto', 5, w=W_INH, **fijo)
    G.con('hpt.arc.{h}.AgRP', 'sal.endo.{h}.TRH', 4, w=W_INH, **fijo)
    G.con('hpt.arc.{h}.AgRP', 'pon.pb.{h}.glu', 4, w=0.08, **fijo)
    G.con('hpt.arc.{h}.AgRP', 'hpt.vmh.{h}.glu', 3, w=W_INH, **fijo)
    G.con('hpt.arc.{h}.AgRP', 'sal.endo.{h}.GnRH', 2, w=W_INH, **fijo)
    G.con('hpt.arc.{h}.POMC', 'hpt.pvn.{h}.preauto', 4, w=0.08, **fijo)
    G.con('hpt.arc.{h}.POMC', 'sal.endo.{h}.TRH', 4, w=0.08, **fijo)
    G.con('hpt.arc.{h}.POMC', 'sal.endo.{h}.CRH', 2, w=0.06, **fijo)
    G.con('hpt.arc.{h}.POMC', 'hpt.vmh.{h}.glu', 3, w=0.08, **fijo)
    G.con('bul.nts.{h}.visceral', 'hpt.arc.{h}.POMC', 3, w=0.08, **fijo)
    G.con('pon.pb.{h}.glu', 'hpt.vmh.{h}.glu', 3, w=0.08, **fijo)
    # ---- hipotálamo lateral
    G.con('pon.pb.{h}.glu', 'hpt.lh.{h}.ORX', 4, w=0.08, **fijo)    # señales viscerales y dolor -> vigilia
    G.con('hpt.lh.{h}.glu', 'mes.pag.{h}.glu', 3, w=0.06, **fijo)
    G.con('hpt.lh.{h}.glu', 'sal.auto.{h}.vago_dorsal', 2, w=0.08, via='fase cefálica', **fijo)
    G.con('hpt.lh.{h}.glu', 'sal.auto.{h}.salivatorio', 2, w=0.08, **fijo)
    # ---- equilibrio hídrico
    G.con(hum, 'hpt.mnpo.{h}.glu', 6, o=sensor(OSM), w=0.12, via='lámina terminal', **fijo)
    G.con(hum, 'hpt.mnpo.{h}.glu', 6, o=sensor(ANG), w=0.12, via='lámina terminal', **fijo)
    G.con(hum, 'sal.endo.{h}.vasopresina', 4, o=sensor(OSM), w=0.12, **fijo)
    G.con('hpt.mnpo.{h}.glu', 'sal.endo.{h}.vasopresina', 8, w=0.10, **fijo)
    G.con('hpt.mnpo.{h}.glu', 'sal.endo.{h}.oxitocina', 3, w=0.08, **fijo)
    G.con('hpt.mnpo.{h}.glu', 'hpt.pvn.{h}.preauto', 4, w=0.08, **fijo)
    G.con('hpt.mnpo.{h}.glu', 'tal.lm.{h}.TC', 3, w=0.08, via='sed -> corteza', **fijo)
    # ---- termorregulación
    G.con(hum, 'hpt.mpo.{h}.GABA', 10, o=sensor(TEMP), w=0.12, **fijo)
    G.con('hpt.mnpo.{h}.glu', 'hpt.mpo.{h}.GABA', 4, w=0.08, **fijo)
    G.con('hpt.mpo.{h}.GABA', 'hpt.dmh.{h}.glu', 14, w=0.35, via='freno de la termogénesis', **fijo)
    # defensa contra el frío: preóptico -| dorsomedial -> rafe pálido -> simpático (genoma/tronco.py); el
    # preóptico frena además directamente al rafe.  Defensa contra el calor: vía sudomotora (abreviada).
    G.con('hpt.mpo.{h}.GABA', 'bul.rafe_palido.{h}.glu', 16, w=0.50, via='freno de la termogénesis', **fijo)
    G.con('hpt.dmh.{h}.glu', 'bul.rafe_palido.{h}.glu', 10, w=0.15, via='defensa contra el frío', **fijo)
    G.con('hpt.dmh.{h}.glu', 'sal.endo.{h}.TRH', 4, w=0.08, via='frío -> eje tiroideo', **fijo)
    G.con(hum, 'hpt.mpo.{h}.glu', 6, o=sensor(TEMP), w=0.12, **fijo)
    G.con('ent.calor.{h}.piel', 'hpt.mpo.{c}.glu', 3, w=0.10, via='parabraquio-preóptica (abreviada)', **fijo)
    G.con('hpt.mpo.{h}.glu', 'sal.auto.{h}.simpatico', 8, d=(3 / 6.0, 4 / 6.0), w=0.12, via='vía sudomotora (abreviada)', **fijo)
    # ---- necesidad social: la compañía la calma; si no, llama (SGPA -> vocalización), estresa (CRH) y
    # desagrada (habénula lateral).  Que el olor o la figura de los demás calmen se aprende (STDP).
    G.con('hpt.mpo.{h}.compania', 'hpt.mpo.{h}.social', 10, w=W_INH, via='la compañía calma la necesidad social', **fijo)
    G.con('amg.come.{h}.glu', 'hpt.mpo.{h}.compania', 3, sigma=1.0, via='estría terminal (olor de los demás; aprendida)')
    G.con('amg.bla.{h}.pir', 'hpt.mpo.{h}.compania', 2, sigma=1.0, via='vía amigdalofugal (contexto social; aprendida)')
    G.con('hpt.mpo.{h}.social', 'mes.pag.{h}.glu', 3, w=0.06, via='llamada de separación', **fijo)
    G.con('hpt.mpo.{h}.social', 'sal.endo.{h}.CRH', 2, w=0.06, via='estrés del aislamiento', **fijo)
    G.con('hpt.mpo.{h}.social', 'epi.habenula.{h}.lateral', 3, w=0.08, via='la soledad desagrada (abreviada)', **fijo)
    # ---- eje del estrés (CRH) y salida autonómica
    G.con('bul.nts.{h}.visceral', 'sal.endo.{h}.CRH', 4, w=0.08, via='haz noradrenérgico ascendente', **fijo)
    G.con('pon.pb.{h}.glu', 'sal.endo.{h}.CRH', 3, w=0.08, **fijo)
    G.con('hpt.dmh.{h}.glu', 'sal.endo.{h}.CRH', 3, w=0.08, **fijo)
    G.con('hpt.mnpo.{h}.glu', 'sal.endo.{h}.CRH', 2, w=0.06, **fijo)
    G.con('hpt.pvn.{h}.preauto', 'bul.rvlm.{h}.glu', 6, w=0.08, via='hipotálamo-espinal', **fijo)
    G.con('hpt.pvn.{h}.preauto', 'sal.auto.{h}.simpatico', 4, w=0.08, via='hipotálamo-espinal', **fijo)
    G.con('hpt.pvn.{h}.preauto', 'sal.auto.{h}.vago_dorsal', 3, w=0.08, **fijo)
    G.con('hpt.dmh.{h}.glu', 'hpt.pvn.{h}.preauto', 4, w=0.08, **fijo)
    G.con('hpt.dmh.{h}.glu', 'bul.rvlm.{h}.glu', 4, w=0.08, **fijo)
    G.con('bul.nts.{h}.visceral', 'hpt.pvn.{h}.preauto', 3, w=0.08, **fijo)
    G.con('bul.nts.{h}.visceral', 'sal.endo.{h}.oxitocina', 3, w=0.08, **fijo)
    # ---- ventromedial y mamilares
    G.con('amg.bla.{h}.pir', 'hpt.vmh.{h}.glu', 3, sigma=1.0)
    G.con('hpt.vmh.{h}.glu', 'mes.pag.{h}.glu', 5, w=0.08, via='conducta defensiva', **fijo)
    G.con('hpt.vmh.{h}.glu', 'prb.bnst.{h}.GABA', 2, w=0.06, **fijo)
    G.con('hpt.mamilar.{h}.glu', 'mes.frm.{h}.glu', 3, w=0.06, via='tracto mamilotegmental', **fijo)
    G.con('hpt.mamilar.{h}.glu', 'mes.rafe_mediano.M.5HT', 2, w=0.06, **fijo)
