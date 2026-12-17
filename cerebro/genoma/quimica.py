# -*- coding: utf-8 -*-
"""
Tablas neuroquímicas: sustancias de transmisión por volumen, núcleos que las
liberan y sobre qué regiones, receptores, perfil de receptores de cada clase
celular y fármacos.

Fuente: 02-celular/04-sinapsis-y-neurotransmisores.md (transmisores y familias
de receptores, acoplamiento Gs/Gi, transmisión por volumen) y la tabla de
neuromoduladores de 01-anatomia/05-tronco-cerebelo.md (núcleos de origen y
proyecciones), más `A.neuromod` del atlas (web/js/anatomy.js).

Lo que SÍ viene de la base de conocimiento: qué núcleo libera qué, hacia
dónde, y el signo de cada receptor (D1-like Gs excitador, D2-like Gi
inhibidor, alfa-2 y 5-HT1A autorreceptores inhibidores, etc.).
Lo que es PARÁMETRO DEL MODELO: las magnitudes numéricas (densidades,
afinidades K, tamaño del efecto, constantes de aclaramiento).
"""
from .corteza import AREAS

# sustancia: nombre, constante de aclaramiento (ms)
SUSTANCIAS = {
    'DA':   dict(nombre='dopamina', tau=300.0),
    '5HT':  dict(nombre='serotonina', tau=800.0),
    'NA':   dict(nombre='noradrenalina', tau=600.0),
    'ACh':  dict(nombre='acetilcolina', tau=150.0),
    'HIS':  dict(nombre='histamina', tau=1500.0),
    'ORX':  dict(nombre='orexina / hipocretina', tau=3000.0),
    'OPI':  dict(nombre='opioides endógenos', tau=2000.0),
    'OXT':  dict(nombre='oxitocina (liberación central)', tau=4000.0),
    'AVP':  dict(nombre='vasopresina (liberación central)', tau=4000.0),
    'CRF':  dict(nombre='CRH central (estrés)', tau=3000.0),
    'CORT': dict(nombre='cortisol (bucle hipotálamo-hipófiso-adrenal)', tau=15000.0),
    'MEL':  dict(nombre='melatonina', tau=10000.0),
    'ADO':  dict(nombre='adenosina (presión de sueño)', tau=20000.0),
}

GRUPOS_REGION = {
    'CORTEZA': list(AREAS) + ['piriform'],
    'TALAMO': ['th_anterior', 'th_md', 'th_vavl', 'th_vp', 'th_lp', 'th_pulvinar', 'th_lgn',
               'th_mgn', 'th_intralaminar', 'th_reticular'],
    'ESTRIADO': ['caudate', 'putamen', 'accumbens'],
    'PALIDO': ['gpe', 'gpi', 'subthalamic'],
    'HIPOTALAMO': ['hypothalamus', 'mammillary', 'pineal'],
    'CEREBELO': ['cb_anterior', 'cb_posterior', 'cb_vermis', 'cb_flocculonodular', 'dentate',
                 'interposed', 'fastigial'],
}

# (sustancia, patrón de poblaciones de origen, lateralidad, {región o GRUPO: densidad de inervación})
# Lateralidad de la liberación ('ipsi' = solo el hemisferio del núcleo; 'bi' = los dos).
# Los núcleos del sistema activador ascendente (locus coeruleus, tuberomamilar,
# orexina, pedunculopontino/laterodorsal) y el rafe son 'bi': son proyecciones difusas
# «a todo el encéfalo» y gobiernan UN solo estado de vigilia.  Con liberación
# ipsilateral cada hemisferio cerraba su propio bucle corteza -> núcleo -> corteza y la
# red caía en una vigilia de un solo hemisferio (ver docs/NEUROQUIMICA.md).  Aproximación:
# en el encéfalo real la proyección cortical del locus coeruleus y la talámica del
# pedunculopontino predominan en el mismo lado, pero los dos lados descargan en sincronía.
# Siguen siendo 'ipsi' las vías que sí están lateralizadas: nigroestriada, mesolímbica,
# prosencéfalo basal -> corteza, septum -> hipocampo e interneuronas del estriado.
LIBERACION = [
    # ---------------- dopamina ----------------
    ('DA', 'gb.snc.*.DA', 'ipsi', {'caudate': 1.0, 'putamen': 1.0, 'gpe': 0.3, 'gpi': 0.2,
                                   'subthalamic': 0.2, 'substantia_nigra': 0.5}),
    ('DA', 'gb.vta.*.DA', 'ipsi', {'accumbens': 1.0, 'amygdala': 0.5, 'hippocampus': 0.3, 'septum': 0.3,
                                   'vta': 0.5, 'basal_forebrain': 0.3, 'habenula': 0.2, 'ofc': 0.4,
                                   'vmpfc': 0.4, 'acc': 0.5, 'dlpfc': 0.35, 'dmpfc': 0.3, 'vlpfc': 0.3,
                                   'frontopolar': 0.25, 'insula_ant': 0.3, 'entorhinal': 0.3,
                                   'premotor': 0.15, 'sma': 0.15, 'm1': 0.15, 'fef': 0.15, 'broca': 0.2,
                                   'temporal_pole': 0.2, 'piriform': 0.2, 'olfactory_bulb': 0.2}),
    # ---------------- serotonina ----------------
    ('5HT', 'mes.rafe_dorsal.M.5HT', 'bi', {'CORTEZA': 0.6, 'ESTRIADO': 0.7, 'amygdala': 0.8, 'TALAMO': 0.5,
                                            'HIPOTALAMO': 0.6, 'substantia_nigra': 0.6, 'vta': 0.6,
                                            'PALIDO': 0.4, 'basal_forebrain': 0.5, 'habenula': 0.5,
                                            'olfactory_bulb': 0.4, 'claustrum': 0.4,
                                            'superior_colliculus': 0.4, 'midbrain': 0.4, 'raphe': 0.8,
                                            'locus_coeruleus': 0.5, 'ppn': 0.5}),
    ('5HT', 'mes.rafe_mediano.M.5HT', 'bi', {'hippocampus': 1.0, 'septum': 0.8, 'entorhinal': 0.5,
                                             'HIPOTALAMO': 0.3, 'habenula': 0.3}),
    ('5HT', 'bul.rafe_magno.M.5HT', 'bi', {'medulla': 0.8, 'pons': 0.5, 'medula_espinal': 0.8,
                                           'periferia': 0.6, 'CEREBELO': 0.2, 'inferior_olive': 0.4}),
    # ---------------- noradrenalina ----------------
    ('NA', 'pon.lc.*.NA', 'bi', {'CORTEZA': 0.8, 'hippocampus': 0.8, 'TALAMO': 0.7, 'amygdala': 0.6,
                                 'HIPOTALAMO': 0.5, 'CEREBELO': 0.5, 'midbrain': 0.5, 'pons': 0.5,
                                 'medulla': 0.5, 'medula_espinal': 0.5, 'periferia': 0.4,
                                 'olfactory_bulb': 0.6, 'basal_forebrain': 0.5, 'septum': 0.5,
                                 'ESTRIADO': 0.1, 'superior_colliculus': 0.4, 'inferior_colliculus': 0.4,
                                 'raphe': 0.7, 'vta': 0.4, 'locus_coeruleus': 0.6, 'ppn': 0.4,
                                 'claustrum': 0.5, 'habenula': 0.3}),
    # ---------------- acetilcolina ----------------
    ('ACh', 'prb.ch4.*.ACh', 'ipsi', {'CORTEZA': 1.0, 'amygdala': 0.8, 'claustrum': 0.5, 'olfactory_bulb': 0.5}),
    ('ACh', 'prb.septum.*.ACh', 'ipsi', {'hippocampus': 1.0}),
    ('ACh', 'mes.ppn.*.ACh', 'bi', {'TALAMO': 1.0, 'substantia_nigra': 0.5, 'vta': 0.5,
                                    'superior_colliculus': 0.4, 'pons': 0.5, 'medulla': 0.3,
                                    'basal_forebrain': 0.3, 'subthalamic': 0.3, 'midbrain': 0.4,
                                    'ppn': 0.4}),
    ('ACh', 'gb.caudate.*.ChI', 'ipsi', {'caudate': 1.0}),
    ('ACh', 'gb.putamen.*.ChI', 'ipsi', {'putamen': 1.0}),
    ('ACh', 'gb.accumbens.*.ChI', 'ipsi', {'accumbens': 1.0}),
    # ---------------- histamina ----------------
    ('HIS', 'hpt.tmn.*.HIS', 'bi', {'CORTEZA': 0.6, 'TALAMO': 0.7, 'HIPOTALAMO': 0.8, 'ESTRIADO': 0.4,
                                    'hippocampus': 0.5, 'amygdala': 0.5, 'basal_forebrain': 0.6,
                                    'locus_coeruleus': 0.5, 'raphe': 0.5, 'ppn': 0.5, 'midbrain': 0.3,
                                    'pons': 0.3}),
    # ---------------- orexina ----------------
    ('ORX', 'hpt.lh.*.ORX', 'bi', {'locus_coeruleus': 1.0, 'raphe': 0.8, 'vta': 0.8, 'HIPOTALAMO': 1.0,
                                   'basal_forebrain': 0.8, 'ppn': 0.8, 'CORTEZA': 0.3,
                                   'th_intralaminar': 0.5, 'septum': 0.4}),
    # ---------------- opioides endógenos ----------------
    ('OPI', 'hpt.arc.*.POMC', 'ipsi', {'midbrain': 0.8, 'vta': 0.8, 'HIPOTALAMO': 0.6, 'amygdala': 0.4,
                                       'accumbens': 0.5, 'TALAMO': 0.3, 'locus_coeruleus': 0.5}),
    # la modulación descendente del dolor es bilateral (SGPA -> bulbo rostroventromedial -> asta dorsal)
    ('OPI', 'mes.pag.*.glu', 'bi', {'medulla': 0.6, 'medula_espinal': 0.8, 'periferia': 0.8, 'raphe': 0.5}),
    # ---------------- péptidos centrales ----------------
    # la del área tegmental ventral excita a sus neuronas de dopamina: así la compañía es una
    # recompensa (Hung 2017; Xiao 2017)
    ('OXT', 'sal.endo.*.oxitocina', 'ipsi', {'amygdala': 0.8, 'septum': 0.6, 'accumbens': 0.6,
                                             'HIPOTALAMO': 0.5, 'medulla': 0.3, 'basal_forebrain': 0.4,
                                             'vta': 0.5}),
    ('AVP', 'sal.endo.*.vasopresina', 'ipsi', {'amygdala': 0.8, 'septum': 0.7, 'HIPOTALAMO': 0.5,
                                               'basal_forebrain': 0.4}),
    ('CRF', 'amg.cem.*.GABA', 'ipsi', {'locus_coeruleus': 1.0, 'raphe': 0.5, 'basal_forebrain': 0.5,
                                       'HIPOTALAMO': 0.4}),
    # ---------------- bucles humorales (cierran por fuera del encéfalo) ----------------
    ('CORT', 'sal.endo.*.CRH', 'bi', {'TODO': 1.0}),
    ('MEL', 'sal.endo.M.pineal', 'bi', {'HIPOTALAMO': 1.0, 'TALAMO': 0.3}),
    ('ADO', 'ctx.*.L23_IT', 'bi', {'TODO': 1.0}),
]

# receptor: sustancia, K (concentración de semiactivación; 1 = nivel tónico),
#           I (corriente a activación completa), gan (cambio de la ganancia sináptica)
RECEPTORES = {
    'D1':    dict(sus='DA', K=2.0, I=+3.0, gan=+0.25, doc='D1-like (Gs): baja afinidad, responde a ráfagas'),
    'D2':    dict(sus='DA', K=0.3, I=-3.0, gan=-0.15, doc='D2-like (Gi): alta afinidad, sensible a las pausas'),
    '5HT1A': dict(sus='5HT', K=0.8, I=-2.5, gan=0.0, doc='5-HT1A (Gi): inhibidor; autorreceptor del rafe'),
    '5HT2A': dict(sus='5HT', K=1.5, I=+2.0, gan=+0.10, doc='5-HT2A (Gq): excitador'),
    '5HT3':  dict(sus='5HT', K=1.5, I=+2.0, gan=0.0, doc='5-HT3 (ionotrópico): excita interneuronas'),
    'A1':    dict(sus='NA', K=1.5, I=+2.0, gan=0.0, doc='alfa-1 (Gq): excitador'),
    'A2':    dict(sus='NA', K=0.5, I=-2.5, gan=0.0, doc='alfa-2 (Gi): inhibidor; autorreceptor del locus coeruleus'),
    'B':     dict(sus='NA', K=1.5, I=+0.8, gan=+0.30, doc='beta (Gs): aumenta la ganancia'),
    'M1':    dict(sus='ACh', K=1.5, I=+2.0, gan=+0.20, doc='muscarínico M1 (Gq): excitador'),
    'M2':    dict(sus='ACh', K=0.8, I=-2.0, gan=0.0, doc='muscarínico M2/M4 (Gi): inhibidor'),
    'N':     dict(sus='ACh', K=1.5, I=+1.5, gan=0.0, doc='nicotínico (ionotrópico): excitador'),
    'H1':    dict(sus='HIS', K=1.2, I=+2.0, gan=0.0, doc='H1 (Gq): excitador, vigilia'),
    'H3':    dict(sus='HIS', K=0.6, I=-1.5, gan=0.0, doc='H3 (Gi): autorreceptor'),
    'OX':    dict(sus='ORX', K=1.0, I=+4.0, gan=0.0, doc='OX1/OX2: excita los núcleos de la vigilia'),
    'MOR':   dict(sus='OPI', K=1.0, I=-3.0, gan=0.0, doc='opioide mu (Gi): inhibidor'),
    'OXTR':  dict(sus='OXT', K=1.2, I=+2.5, gan=0.0, doc='receptor de oxitocina'),
    'V1A':   dict(sus='AVP', K=1.2, I=+2.0, gan=0.0, doc='receptor V1a de vasopresina'),
    'CRF1':  dict(sus='CRF', K=1.2, I=+3.0, gan=0.0, doc='receptor CRF1: activación por estrés'),
    'GR':    dict(sus='CORT', K=1.5, I=-2.5, gan=0.0, doc='receptor de glucocorticoides: retroalimentación negativa'),
    'MT':    dict(sus='MEL', K=1.2, I=-2.0, gan=0.0, doc='receptores MT1/MT2 de melatonina'),
    'AD1':   dict(sus='ADO', K=1.5, I=-2.5, gan=0.0, doc='adenosina A1 (Gi): inhibidor'),
    'AD2A':  dict(sus='ADO', K=1.5, I=+2.0, gan=0.0, doc='adenosina A2A (Gs): excitador'),
}

# clase celular (Tipo.clase) -> {receptor: densidad relativa}
PERFIL = {
    'pir':      {'D1': 0.5, '5HT1A': 0.5, '5HT2A': 0.4, 'A1': 0.5, 'B': 0.5, 'M1': 1.0, 'H1': 0.5, 'AD1': 0.6, 'GR': 0.2},
    'pir_et':   {'D1': 0.5, '5HT1A': 0.3, '5HT2A': 0.8, 'A1': 0.6, 'B': 0.4, 'M1': 1.0, 'H1': 0.5, 'AD1': 0.6},
    'pv':       {'D1': 0.3, '5HT2A': 0.2, 'A1': 0.4, 'M1': 0.3, 'N': 0.2, 'H1': 0.3},
    'sst':      {'M1': 0.6, 'N': 0.4, 'A1': 0.4, '5HT2A': 0.2},
    'vip':      {'N': 1.0, '5HT3': 1.0, 'M1': 0.5, 'A1': 0.5},
    'lamp5':    {'N': 0.8, '5HT3': 0.8},
    'tc':       {'M1': 0.8, 'N': 0.6, 'A1': 1.0, 'B': 0.5, 'H1': 1.0, '5HT2A': 0.2, 'OX': 0.3, 'AD1': 0.5},
    'trn':      {'M2': 1.0, 'A1': 0.8, '5HT2A': 0.5, 'H1': 0.3},
    'msn_d1':   {'D1': 1.0, 'M2': 0.6, 'AD1': 0.3, 'MOR': 0.4},
    'msn_d2':   {'D2': 1.0, 'AD2A': 0.8, 'M1': 0.5},
    'fsi':      {'D1': 0.5, 'N': 0.5},
    'chi':      {'D2': 0.8, 'M2': 0.5},
    'gpe':      {'D2': 0.3, '5HT1A': 0.2},
    'gpi':      {'D1': 0.2, '5HT1A': 0.2},
    'stn':      {'D1': 0.3, '5HT2A': 0.2, 'M1': 0.3},
    'da':       {'D2': 0.8, 'N': 0.8, 'OX': 0.8, 'A1': 0.4, '5HT2A': 0.2, 'OXTR': 0.5},
    'gaba_vta': {'MOR': 1.0, 'N': 0.4},
    '5ht':      {'5HT1A': 1.0, 'A1': 1.0, 'OX': 0.8, 'H1': 0.5, 'CRF1': 0.4},
    # La adenosina lleva la presión de sueño al interruptor sueño-vigilia (cerebro/sueno.py).  Por receptores
    # A1 frena a los núcleos de la vigilia: el prosencéfalo basal (Arrigoni y otros 2006), el tuberomamilar
    # (Oishi y otros 2008), las neuronas de orexina (Liu y Gao 2007), el locus coeruleus (Regenold e Illes
    # 1990) y los colinérgicos del tegmento mesopontino (Rainnie y otros 1994).  Por A2A excita al VLPO
    # (Gallopin y otros 2005).  Densidades elegidas: con la mitad, el interruptor apenas dependía de ella y
    # en la mitad de los cerebros nuevos el sueño no llegaba ni con la presión al máximo.
    'na':       {'A2': 1.0, 'OX': 1.0, '5HT1A': 0.4, 'MOR': 0.6, 'H1': 0.4, 'CRF1': 1.0, 'AD1': 1.2},
    'ach_bf':   {'AD1': 2.0, 'OX': 0.8, 'H1': 0.6, 'A1': 0.6, '5HT1A': 0.5, 'CRF1': 0.4},
    'ach_ppn':  {'M2': 0.8, 'A2': 0.6, '5HT1A': 0.8, 'OX': 0.6, 'H1': 0.4, 'AD1': 1.6},
    'his':      {'OX': 1.0, 'H3': 0.8, 'AD1': 0.8},
    'orx':      {'A2': 0.5, '5HT1A': 0.6, 'AD1': 1.2},
    'pept':     {},
    'vlpo':     {'A2': 1.0, '5HT1A': 0.6, 'M2': 0.5, 'AD2A': 2.0},
    'agrp':     {'MOR': 0.3},
    # necesidad social: los opioides la calman (Panksepp 1978); la compañía, con oxitocina (Liu 2025)
    'social':   {'MOR': 1.0, 'A1': 0.3},
    'compania': {'OXTR': 1.0, 'A1': 0.2},
    'scn':      {'MT': 1.0, '5HT1A': 0.3},
    'glu':      {'A1': 0.3, '5HT1A': 0.3, 'M1': 0.3},
    'gaba':     {'A1': 0.2},
    'amg_pir':  {'D1': 0.6, 'B': 1.0, 'M1': 0.8, '5HT2A': 0.5, '5HT1A': 0.4, 'GR': 0.3},
    'amg_gaba': {'D1': 0.5, 'OXTR': 1.0, 'MOR': 0.8},
    'cem':      {'V1A': 1.0, 'MOR': 0.3},
    'hip':      {'D1': 0.4, '5HT1A': 0.8, 'A1': 0.4, 'B': 0.6, 'M1': 1.2, 'H1': 0.3, 'AD1': 0.6, 'GR': 0.6},
    'mitral':   {'B': 0.5, 'M1': 0.3, 'D2': 0.3},
    'purk':     {'B': 0.4, '5HT1A': 0.2},
    'dcn':      {'5HT2A': 0.3, 'B': 0.3},
    'io':       {'5HT2A': 0.3},
    'granulo':  {},
    'moto':     {'A1': 0.8, '5HT2A': 1.0},
    'pregang':  {'A2': 0.5},
    'neuroend': {},
    'crh':      {'GR': 1.0, 'A1': 0.8, '5HT2A': 0.4, 'CRF1': 0.3},
    'mag':      {'A1': 0.5, 'MOR': 0.5},
}

# modulación presináptica de una vía: (patrón del origen, receptor, coeficiente)
# ganancia = 1 + suma(coef * cambio relativo de la activación del receptor en el
# compartimento del terminal), acotada a [0.1, 2]
PRESINAPTICA = [
    ('ent.dolor.*', 'MOR', -0.70),     # analgesia opioide en el asta dorsal
    ('ent.dolor.*', '5HT1A', -0.30),   # vía descendente serotoninérgica (rafe magno)
    ('ent.dolor.*', 'A2', -0.30),      # vía descendente noradrenérgica (alfa-2)
]

# fármacos: recaptacion = factor sobre la constante de aclaramiento; liberacion = factor
# sobre la liberación; agonista = ocupación añadida (en unidades de K);
# antagonista = factor competitivo sobre K; gaba_a / nmda = factor global de conductancia
FARMACOS = {
    'cocaina':        dict(doc='bloqueo de la recaptación de dopamina, noradrenalina y serotonina',
                           recaptacion={'DA': 3.0, 'NA': 2.5, '5HT': 2.0}),
    'anfetamina':     dict(doc='liberación de catecolaminas y bloqueo de su recaptación',
                           liberacion={'DA': 2.5, 'NA': 2.0}, recaptacion={'DA': 2.0}),
    'isrs':           dict(doc='inhibidor selectivo de la recaptación de serotonina',
                           recaptacion={'5HT': 3.0}),
    'levodopa':       dict(doc='precursor de la dopamina: aumenta su síntesis', liberacion={'DA': 2.0}),
    'reserpina':      dict(doc='vacía las vesículas de monoaminas',
                           liberacion={'DA': 0.15, 'NA': 0.15, '5HT': 0.15}),
    'haloperidol':    dict(doc='antagonista D2 (antipsicótico típico)', antagonista={'D2': 4.0}),
    'agonista_d2':    dict(doc='agonista D2 (tipo pramipexol)', agonista={'D2': 1.5}),
    'cafeina':        dict(doc='antagonista de los receptores de adenosina',
                           antagonista={'AD1': 3.0, 'AD2A': 3.0}),
    'nicotina':       dict(doc='agonista nicotínico', agonista={'N': 1.5}),
    'escopolamina':   dict(doc='antagonista muscarínico', antagonista={'M1': 4.0, 'M2': 4.0}),
    'fisostigmina':   dict(doc='inhibidor de la acetilcolinesterasa', recaptacion={'ACh': 3.0}),
    'morfina':        dict(doc='agonista opioide mu', agonista={'MOR': 2.5}),
    'naloxona':       dict(doc='antagonista opioide', antagonista={'MOR': 6.0}),
    'benzodiacepina': dict(doc='modulador positivo del receptor GABA_A', gaba_a=1.6),
    'alcohol':        dict(doc='potencia GABA_A y frena NMDA', gaba_a=1.3, nmda=0.7),
    'ketamina':       dict(doc='antagonista del receptor NMDA', nmda=0.4),
    'clonidina':      dict(doc='agonista alfa-2', agonista={'A2': 2.0}),
    'propranolol':    dict(doc='antagonista beta', antagonista={'B': 4.0}),
    'psilocibina':    dict(doc='agonista 5-HT2A', agonista={'5HT2A': 2.0}),
    'antihistaminico': dict(doc='antagonista H1 (sedante)', antagonista={'H1': 4.0}),
    'suvorexant':     dict(doc='antagonista de los receptores de orexina', antagonista={'OX': 5.0}),
    'melatonina':     dict(doc='agonista de los receptores de melatonina', agonista={'MT': 2.0}),
}

NO_MODELADO = ('endocannabinoides (señal retrógrada), óxido nítrico, glicina, sinapsis eléctricas '
               '(uniones comunicantes) y cotransmisión: descritos en la base de conocimiento, '
               'no implementados en esta versión.')
