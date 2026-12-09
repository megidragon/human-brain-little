# -*- coding: utf-8 -*-
"""
Cerebelo: el 80 % de las neuronas de la red.

Circuito (01-anatomia/05-tronco-cerebelo.md):
  fibras musgosas -> células granulosas -> fibras paralelas -> Purkinje (GABA)
  -> núcleos profundos;  oliva inferior contralateral -> fibra trepadora
  (una por célula de Purkinje);  depresión a largo plazo de la sinapsis
  paralela-Purkinje cuando coincide con la trepadora (Marr-Albus-Ito).

Tres divisiones funcionales con su núcleo de salida:
  vestibulocerebelo (X)            -> núcleos vestibulares
  espinocerebelo (vermis/paravermis) -> fastigio / interpuesto
  cerebrocerebelo (hemisferios)     -> dentado
Topografía de Buckner: lóbulo anterior y VIII somatomotores; Crus I/II
frontoparietales y de la red por defecto.

Cada célula granulosa admite 4 entradas excitadoras (sus ~4 dendritas) y se
simula por eventos.
"""

# bloque: (fracción de granulosas, región, núcleo de salida, fuentes musgosas, mni, descripción)
BLOQUES = {
    'ant':       (0.10, 'cb_anterior', 'interpuesto', {'np_motor': 2.0, 'espino': 1.5, 'lrn': 0.5},
                  (-18, -46, -24), 'lóbulo anterior (I-V), hemisferio: somatomotor'),
    'VI':        (0.10, 'cb_posterior', 'dentado', {'np_motor': 1.5, 'np_asoc': 1.5, 'np_visaud': 1.0},
                  (-26, -58, -22), 'lóbulo VI'),
    'crusI':     (0.19, 'cb_posterior', 'dentado', {'np_asoc': 4.0},
                  (-38, -68, -30), 'Crus I: redes frontoparietal y por defecto'),
    'crusII':    (0.17, 'cb_posterior', 'dentado', {'np_asoc': 4.0},
                  (-30, -76, -40), 'Crus II: redes frontoparietal y por defecto'),
    'VIIB':      (0.07, 'cb_posterior', 'dentado', {'np_asoc': 3.0, 'np_motor': 1.0},
                  (-28, -70, -48), 'lóbulo VIIB'),
    'VIII':      (0.09, 'cb_posterior', 'interpuesto', {'np_motor': 2.0, 'espino': 1.5, 'lrn': 0.5},
                  (-22, -58, -52), 'lóbulo VIII: segunda representación somatomotora'),
    'IX':        (0.06, 'cb_posterior', 'dentado', {'np_asoc': 2.0, 'np_visaud': 1.0, 'vestnuc': 1.0},
                  (-10, -52, -46), 'lóbulo IX (amígdala cerebelosa)'),
    'verm_ant':  (0.08, 'cb_vermis', 'fastigio', {'espino': 2.5, 'lrn': 1.0, 'np_motor': 0.5},
                  (-3, -50, -14), 'vermis anterior: postura y marcha'),
    'verm_post': (0.10, 'cb_vermis', 'fastigio', {'np_visaud': 2.0, 'np_asoc': 1.0, 'espino': 1.0},
                  (-3, -68, -26), 'vermis posterior: oculomotor y límbico'),
    'X':         (0.04, 'cb_flocculonodular', 'vestibular', {'vest1': 2.0, 'vestnuc': 2.0},
                  (-20, -35, -45), 'lóbulo floculonodular (X): vestibulocerebelo'),
}

# fuente musgosa -> (plantilla de población, dispersión topográfica, descripción de la vía)
MUSGOSAS = {
    'np_motor':  ('pon.np.{c}.motor', 0.3, 'pontocerebelosa (pedúnculo cerebeloso medio, cruzada)'),
    'np_asoc':   ('pon.np.{c}.asoc', 0.3, 'pontocerebelosa (pedúnculo cerebeloso medio, cruzada)'),
    'np_visaud': ('pon.np.{c}.visaud', 0.3, 'pontocerebelosa (pedúnculo cerebeloso medio, cruzada)'),
    'espino':    ('ent.propio.{h}.cuerpo', 0.12, 'espinocerebelosa (pedúnculo cerebeloso inferior, ipsilateral)'),
    'lrn':       ('bul.lrn.{h}.glu', 0.3, 'reticulocerebelosa (pedúnculo cerebeloso inferior)'),
    'vest1':     ('ent.vestibular.{h}.ganglio', 0.2, 'vestibulocerebelosa primaria (cn8)'),
    'vestnuc':   ('pon.vestibular.{h}.glu', 0.3, 'vestibulocerebelosa secundaria'),
}

PURKINJE_POR_LADO = 3200          # sobrerrepresentadas (1 por cada ~1000 granulosas)
NUCLEOS = {
    # nombre: (región, neuronas de proyección, neuronas nucleo-olivares)
    'dentado': ('dentate', 500, 100),
    'interpuesto': ('interposed', 200, 50),
    'fastigio': ('fastigial', 150, 40),
}


def n_purkinje(bloque):
    return int(round(BLOQUES[bloque][0] * PURKINJE_POR_LADO))


def intervalos_oliva():
    """Zona de la oliva inferior contralateral que inerva cada bloque."""
    inter, x = {}, 0.0
    for b, datos in BLOQUES.items():
        inter[b] = (x, x + datos[0])
        x += datos[0]
    return inter


def poblaciones(G):
    for b, (frac, region, nuc, fuentes, mni, doc) in BLOQUES.items():
        npc = n_purkinje(b)
        cb = dict(division='cerebelo', mni=mni)
        G.pob(f'cbl.{b}.' + '{h}.granulo', 'GRANULO_CB', frac, region, ajustable='cerebelo',
              cap_e=4, cap_i=2, n_min=200, doc=f'{doc}: células granulosas', **cb)
        G.pob(f'cbl.{b}.' + '{h}.purkinje', 'PURK', npc, region, doc=f'{doc}: células de Purkinje', **cb)
        G.pob(f'cbl.{b}.' + '{h}.golgi', 'GOLGI', npc, region, doc=f'{doc}: células de Golgi', **cb)
        G.pob(f'cbl.{b}.' + '{h}.mli', 'MLI', 2 * npc, region, doc=f'{doc}: interneuronas de la capa molecular', **cb)
    for nuc, (region, n_glu, n_no) in NUCLEOS.items():
        G.pob(f'cbl.{nuc}.' + '{h}.glu', 'DCN', n_glu, region, division='cerebelo',
              doc=f'núcleo {nuc}: neuronas de proyección')
        G.pob(f'cbl.{nuc}.' + '{h}.NO', 'DCN_NO', n_no, region, division='cerebelo',
              doc=f'núcleo {nuc}: neuronas nucleo-olivares (GABA)')


def conexiones(G):
    ped = 'cerebellar_peduncles'
    io = intervalos_oliva()
    # reparto de cada núcleo profundo entre los bloques que lo inervan
    total_nuc = {}
    for b, datos in BLOQUES.items():
        total_nuc[datos[2]] = total_nuc.get(datos[2], 0) + n_purkinje(b)
    cursor = {nuc: 0.0 for nuc in total_nuc}

    for b, (frac, region, nuc, fuentes, mni, doc) in BLOQUES.items():
        pre = f'cbl.{b}.' + '{h}.'
        gr, pc, go, ml = pre + 'granulo', pre + 'purkinje', pre + 'golgi', pre + 'mli'
        # ---- fibras musgosas -> granulosas (peso fijo: 3 de 4 entradas coincidentes disparan)
        principal = max(fuentes, key=fuentes.get)
        for fuente, k in fuentes.items():
            origen, sigma, via = MUSGOSAS[fuente]
            G.con(origen, gr, k, regla='fija', w=0.42, sigma=sigma, sobre=0.0, vigor=0.5,
                  hebb=False, via='fibras musgosas: ' + via)
            if fuente == principal:
                G.con(origen, go, 10, regla='fija', w=0.05, sigma=sigma, via='fibras musgosas: ' + via)
        # ---- capa granular y molecular
        G.con(go, gr, 2, regla='fija', w=0.5, sigma=0.12, sobre=0.0, vigor=0.5, via='glomérulo cerebeloso')
        G.con(gr, pc, 3000, regla='cerebelo', w=0.008, sigma=0.2, sobre=0.0, vigor=0.5, hebb=False,
              via='fibras paralelas')
        G.con(gr, ml, 400, regla='fija', w=0.006, sigma=0.2, sobre=0.0, vigor=0.5, via='fibras paralelas')
        G.con(gr, go, 300, regla='fija', w=0.006, sigma=0.3, sobre=0.0, vigor=0.5, via='fibras paralelas')
        G.con(ml, pc, 10, regla='fija', w=0.10, sigma=0.2, via='células estrelladas y en cesta')
        G.con(ml, ml, 4, regla='fija', w=0.06, sigma=0.2, via='local')
        # ---- fibra trepadora: una por Purkinje, desde la oliva contralateral
        G.con('bul.oliva.{c}.IO', pc, 1, canal='trepadora', regla='fija', w=0.6, o=io[b], sigma=1.0,
              unico=True, sobre=0.6, vigor=0.6, via='fibras trepadoras (' + ped + ', cruzadas)')
        # ---- salida de Purkinje
        if nuc == 'vestibular':
            G.con(pc, 'pon.vestibular.{h}.glu', 15, regla='fija', w=0.08, sigma=1.0, via='floculovestibular')
            G.con(pc, 'cbl.fastigio.{h}.glu', 4, regla='fija', w=0.06, sigma=1.0, via='corticonuclear')
        else:
            ancho = n_purkinje(b) / float(total_nuc[nuc])
            d = (cursor[nuc], min(1.0, cursor[nuc] + ancho))
            cursor[nuc] += ancho
            G.con(pc, f'cbl.{nuc}.' + '{h}.glu', 30, d=d, regla='fija', w=0.06, sigma=0.3, via='corticonuclear')
            G.con(pc, f'cbl.{nuc}.' + '{h}.NO', 20, d=d, regla='fija', w=0.06, sigma=0.3, via='corticonuclear')

    # ---- colaterales excitadoras a los núcleos profundos
    col = dict(regla='fija', sigma=1.0, w=0.05)
    G.con('pon.np.{c}.asoc', 'cbl.dentado.{h}.glu', 10, via='colaterales musgosas', **col)
    G.con('pon.np.{c}.motor', 'cbl.dentado.{h}.glu', 3, via='colaterales musgosas', **col)
    G.con('pon.np.{c}.motor', 'cbl.interpuesto.{h}.glu', 8, via='colaterales musgosas', **col)
    G.con('ent.propio.{h}.cuerpo', 'cbl.interpuesto.{h}.glu', 4, via='colaterales musgosas', **col)
    G.con('bul.lrn.{h}.glu', 'cbl.interpuesto.{h}.glu', 4, via='colaterales musgosas', **col)
    G.con('bul.lrn.{h}.glu', 'cbl.fastigio.{h}.glu', 6, via='colaterales musgosas', **col)
    G.con('pon.vestibular.{h}.glu', 'cbl.fastigio.{h}.glu', 4, via='colaterales musgosas', **col)
    G.con('ent.propio.{h}.cuerpo', 'cbl.fastigio.{h}.glu', 4, via='colaterales musgosas', **col)
    for nuc in NUCLEOS:
        G.con('bul.oliva.{c}.IO', f'cbl.{nuc}.' + '{h}.glu', 3, via='colaterales trepadoras', **col)
        # asa nucleo-olivar: cierra el bucle de error
        G.con(f'cbl.{nuc}.' + '{h}.NO', 'bul.oliva.{c}.IO', 8, regla='fija', w=0.12, sigma=1.0,
              via='nucleo-olivar (' + ped + ', cruzada)')
    # ---- señales de error hacia la oliva inferior
    err = dict(regla='fija', sigma=1.0, w=0.08)
    G.con('ent.propio.{h}.cuerpo', 'bul.oliva.{c}.IO', 3, via='espino-olivar (cruzada)', **err)
    G.con('ent.tacto.{h}.cuerpo', 'bul.oliva.{c}.IO', 2, via='espino-olivar (cruzada)', **err)
    G.con('ent.dolor.{h}.cuerpo', 'bul.oliva.{c}.IO', 2, via='espino-olivar (cruzada)', **err)
    G.con('mes.rojo.{h}.parvo', 'bul.oliva.{h}.IO', 6, via='tracto tegmental central (rubro-olivar)', **err)
    G.con('mes.pretecto.{h}.glu', 'bul.oliva.{h}.IO', 2, via='error visual (deslizamiento retiniano)', **err)
    G.con('mes.cs.{h}.profundo', 'bul.oliva.{c}.IO', 2, via='tecto-olivar', **err)
    G.con('pon.vestibular.{h}.glu', 'bul.oliva.{h}.IO', 2, via='vestíbulo-olivar', **err)
    # ---- núcleo reticular lateral
    G.con('ent.propio.{h}.cuerpo', 'bul.lrn.{h}.glu', 6, regla='fija', w=0.10, sigma=0.2, via='espinorreticular')
    G.con('ent.tacto.{h}.cuerpo', 'bul.lrn.{h}.glu', 3, regla='fija', w=0.10, sigma=0.2, via='espinorreticular')
    G.con('mes.rojo.{c}.magno', 'bul.lrn.{h}.glu', 3, regla='fija', w=0.08, sigma=1.0, via='rubrobulbar')
    # ---- salidas de los núcleos profundos (pedúnculo cerebeloso superior, cruzado)
    sal = dict(regla='fija', sigma=0.3)
    G.con('cbl.dentado.{h}.glu', 'tal.vl.{c}.TC', 8, w=0.10, via='dentato-rubro-talámica (' + ped + ')', **sal)
    G.con('cbl.dentado.{h}.glu', 'tal.md.{c}.TC', 2, w=0.08, via='dentato-talámica (' + ped + ')', **sal)
    G.con('cbl.dentado.{h}.glu', 'tal.il.{c}.TC', 2, w=0.08, via='dentato-talámica (' + ped + ')', **sal)
    G.con('cbl.dentado.{h}.glu', 'mes.rojo.{c}.parvo', 6, w=0.08, via='dentato-rúbrica (' + ped + ')', **sal)
    G.con('cbl.interpuesto.{h}.glu', 'mes.rojo.{c}.magno', 8, w=0.08, via='interpósito-rúbrica (' + ped + ')', **sal)
    G.con('cbl.interpuesto.{h}.glu', 'tal.vl.{c}.TC', 4, w=0.10, via='interpósito-talámica (' + ped + ')', **sal)
    G.con('cbl.fastigio.{h}.glu', 'pon.vestibular.{h}.glu', 5, w=0.08, via='fastigiovestibular', **sal)
    G.con('cbl.fastigio.{h}.glu', 'pon.vestibular.{c}.glu', 3, w=0.08, via='fascículo uncinado del cerebelo', **sal)
    for lado in ('{h}', '{c}'):
        G.con('cbl.fastigio.{h}.glu', 'pon.frp.' + lado + '.glu', 4, w=0.06, via='fastigiorreticular', **sal)
        G.con('cbl.fastigio.{h}.glu', 'bul.frb.' + lado + '.glu', 4, w=0.06, via='fastigiorreticular', **sal)
    G.con('cbl.fastigio.{h}.glu', 'tal.vl.{c}.TC', 2, w=0.08, via='fastigio-talámica', **sal)
    G.con('cbl.fastigio.{h}.glu', 'mes.cs.{c}.profundo', 2, w=0.06, via='fastigiotectal', **sal)
