# -*- coding: utf-8 -*-
"""
Estructuras del «genoma» de la red.

El genoma NO contiene sinapsis.  Solo declara:
  * qué poblaciones existen (tipo celular, región del atlas, tamaño, papel);
  * qué proyecciones están permitidas (origen, destino, grado de entrada
    objetivo, topografía, regla de plasticidad, tracto por el que viajan).
Las sinapsis concretas las crea la propia red durante el desarrollo
(`nucleo.crecer` / `nucleo.podar`).

Los identificadores de región son los del atlas 3D del proyecto
(`web/js/data/SCHEMA.md`); los que no existen allí se marcan en REGIONES_EXTRA.
"""
from dataclasses import dataclass, field

N_TOTAL = 8_000_000          # neuronas a escala 1
N_CEREBELO = 6_400_000       # 80 % (base de conocimiento: 69,03 de 86,1 mil millones)

HEMIS = (('I', 'D'), ('D', 'I'))


# --------------------------------------------------------------------------
# Tipos celulares (dinámica de Izhikevich + propiedades de transmisión)
# --------------------------------------------------------------------------
@dataclass
class Tipo:
    nombre: str
    abcd: tuple            # parámetros de Izhikevich
    signo: int             # +1 excitadora, -1 inhibidora, 0 sin sinapsis rápidas
    transmisor: str
    tasa: float            # tasa objetivo de la homeostasis (Hz)
    homeo: str = 'escala'  # 'escala' (escalado sináptico) | 'intrinseca' (marcapasos)
    sesgo: float = 0.0     # corriente intrínseca inicial
    nmda: float = 1.0      # relación de carga NMDA/AMPA
    ruido: float = 1.0     # factor del ruido de fondo
    clase: str = ''        # perfil de receptores (genoma/quimica.py)
    doc: str = ''


RS = (0.02, 0.2, -65.0, 8.0)      # disparo regular
IB = (0.02, 0.2, -55.0, 4.0)      # ráfagas intrínsecas
CH = (0.02, 0.2, -50.0, 2.0)      # «chattering»
FS = (0.1, 0.2, -65.0, 2.0)       # disparo rápido
LTS = (0.02, 0.25, -65.0, 2.0)    # umbral bajo
TCP = (0.02, 0.25, -65.0, 0.05)   # talamocortical (rebote en ráfaga)

TIPOS = {}


def _t(nombre, abcd, signo, tx, tasa, homeo='escala', sesgo=0.0, nmda=1.0,
       ruido=1.0, clase='', doc=''):
    TIPOS[nombre] = Tipo(nombre, abcd, signo, tx, tasa, homeo, sesgo, nmda,
                         ruido, clase or nombre.lower(), doc)


# --- corteza
_t('PIR_IT', RS, +1, 'glutamato', 3.0, clase='pir', doc='piramidal intratelencefálica (L2/3, L5)')
_t('PIR_ET', IB, +1, 'glutamato', 4.0, clase='pir_et', doc='piramidal extratelencefálica de L5 (proyección subcortical)')
_t('ESTRELLADA', RS, +1, 'glutamato', 4.0, clase='pir', doc='neurona espinosa de L4, receptora talámica')
_t('PIR_CT', RS, +1, 'glutamato', 2.0, clase='pir', doc='piramidal corticotalámica de L6')
_t('PV', FS, -1, 'GABA', 10.0, nmda=0.3, clase='pv', doc='interneurona parvalbúmina (inhibición perisomática)')
_t('SST', LTS, -1, 'GABA', 5.0, nmda=0.5, clase='sst', doc='interneurona somatostatina (inhibición dendrítica)')
_t('VIP', (0.02, 0.2, -65.0, 4.0), -1, 'GABA', 5.0, nmda=0.5, clase='vip', doc='interneurona VIP (desinhibición: VIP -| SST)')
_t('LAMP5', RS, -1, 'GABA', 3.0, nmda=0.5, clase='lamp5', doc='neurogliaforme de L1 (inhibición lenta tipo GABA_B)')
# --- tálamo
_t('TC', TCP, +1, 'glutamato', 8.0, clase='tc', doc='neurona de relevo talamocortical (modo tónico / ráfaga)')
_t('TRN', LTS, -1, 'GABA', 10.0, clase='trn', doc='núcleo reticular del tálamo')
# --- ganglios basales
_t('MSN_D1', RS, -1, 'GABA', 1.0, sesgo=-1.5, nmda=1.5, clase='msn_d1', doc='espinosa media de la vía directa (D1)')
_t('MSN_D2', RS, -1, 'GABA', 1.0, sesgo=-1.5, nmda=1.5, clase='msn_d2', doc='espinosa media de la vía indirecta (D2)')
_t('FSI', FS, -1, 'GABA', 10.0, nmda=0.3, clase='fsi', doc='interneurona estriatal de disparo rápido')
_t('CHI', RS, 0, 'acetilcolina', 5.0, 'intrinseca', 4.0, clase='chi', doc='interneurona colinérgica tónica del estriado')
_t('GPE', FS, -1, 'GABA', 40.0, 'intrinseca', 10.0, clase='gpe', doc='globo pálido externo (tónica)')
_t('GPI', FS, -1, 'GABA', 60.0, 'intrinseca', 14.0, clase='gpi', doc='globo pálido interno / salida de los ganglios basales')
_t('SNR', FS, -1, 'GABA', 60.0, 'intrinseca', 14.0, clase='gpi', doc='sustancia negra reticulada')
_t('VP', FS, -1, 'GABA', 30.0, 'intrinseca', 8.0, clase='gpe', doc='pálido ventral')
_t('STN', (0.05, 0.2, -65.0, 4.0), +1, 'glutamato', 20.0, 'intrinseca', 8.0, clase='stn', doc='núcleo subtalámico')
# --- neuromoduladores (transmisión por volumen)
_t('DA', (0.02, 0.2, -60.0, 6.0), 0, 'dopamina', 4.0, 'intrinseca', 4.5, nmda=2.0, clase='da', doc='neurona dopaminérgica (marcapasos lento, ráfagas con excitación)')
_t('SER', RS, 0, 'serotonina', 1.5, 'intrinseca', 4.0, clase='5ht', doc='neurona serotoninérgica del rafe')
_t('NA', RS, 0, 'noradrenalina', 2.0, 'intrinseca', 4.0, clase='na', doc='neurona noradrenérgica del locus coeruleus')
_t('ACH_PB', RS, 0, 'acetilcolina', 4.0, 'intrinseca', 4.5, clase='ach_bf', doc='colinérgica del prosencéfalo basal (Ch1-Ch4)')
_t('ACH_TR', RS, 0, 'acetilcolina', 4.0, 'intrinseca', 4.5, clase='ach_ppn', doc='colinérgica del tronco (Ch5-Ch6, PPN/LDT)')
_t('HIS', RS, 0, 'histamina', 3.0, 'intrinseca', 4.5, clase='his', doc='histaminérgica del núcleo tuberomamilar')
_t('ORX', RS, 0, 'orexina', 3.0, 'intrinseca', 4.5, clase='orx', doc='neurona de orexina/hipocretina del hipotálamo lateral')
_t('PEPT', RS, 0, 'péptido', 3.0, 'intrinseca', 4.5, clase='pept', doc='neurona peptidérgica central (liberación por volumen)')
# --- genéricas subcorticales
_t('GLU', RS, +1, 'glutamato', 5.0, clase='glu', doc='excitadora subcortical genérica')
_t('GLU_T', RS, +1, 'glutamato', 10.0, 'intrinseca', 6.0, clase='glu', doc='excitadora subcortical tónica')
_t('GLU_R', IB, +1, 'glutamato', 6.0, clase='glu', doc='excitadora reticular / premotora (ráfagas)')
_t('GABA', FS, -1, 'GABA', 8.0, nmda=0.3, clase='gaba', doc='inhibidora subcortical genérica')
_t('GABA_T', FS, -1, 'GABA', 15.0, 'intrinseca', 7.0, clase='gaba', doc='inhibidora subcortical tónica')
_t('GABA_VTA', FS, -1, 'GABA', 15.0, 'intrinseca', 7.0, clase='gaba_vta', doc='GABAérgica del ATV / RMTg (receptores opioides mu)')
_t('VLPO', FS, -1, 'GABA', 4.0, 'intrinseca', 5.0, clase='vlpo', doc='GABA/galanina del área preóptica ventrolateral (promotora del sueño)')
_t('AGRP', RS, -1, 'GABA', 3.0, 'intrinseca', 4.5, clase='agrp', doc='AgRP/NPY/GABA del núcleo arcuato (hambre)')
_t('SOCIAL', RS, +1, 'glutamato', 3.0, 'intrinseca', 4.5, clase='social',
   doc='preóptica medial: neurona de la necesidad social (tónica en soledad; la frenan la compañía y los opioides)')
_t('GABA_SOC', FS, -1, 'GABA', 2.0, clase='compania',
   doc='preóptica medial: neurona de la compañía (la enciende el contacto; frena la necesidad social)')
_t('SCN', RS, -1, 'GABA', 6.0, 'intrinseca', 5.0, clase='scn', doc='núcleo supraquiasmático')
_t('RITMO', (0.004, 0.2, -52.0, 0.7), +1, 'glutamato', 6.0, 'intrinseca', 6.0, clase='glu', doc='marcapasos respiratorio (complejo pre-Bötzinger)')
# --- sistema límbico
_t('PIR_AMG', RS, +1, 'glutamato', 2.0, clase='amg_pir', doc='principal de la amígdala basolateral')
_t('GABA_AMG', FS, -1, 'GABA', 6.0, clase='amg_gaba', doc='GABAérgica amigdalina (central lateral, intercaladas)')
_t('GABA_CEM', RS, -1, 'GABA', 4.0, clase='cem', doc='salida de la amígdala central medial')
_t('GRANULO_DG', RS, +1, 'glutamato', 0.6, clase='hip', doc='célula granulosa del giro dentado (código disperso)')
_t('CA3', IB, +1, 'glutamato', 2.0, clase='hip', doc='piramidal de CA3 (red recurrente autoasociativa)')
_t('CA1', RS, +1, 'glutamato', 2.0, clase='hip', doc='piramidal de CA1')
_t('SUB', IB, +1, 'glutamato', 4.0, clase='hip', doc='piramidal del subículo (salida del hipocampo)')
_t('MITRAL', RS, +1, 'glutamato', 6.0, clase='mitral', doc='célula mitral/empenachada del bulbo olfatorio')
_t('GRANULO_OB', FS, -1, 'GABA', 4.0, nmda=1.0, clase='gaba', doc='granulosa/periglomerular del bulbo olfatorio')
# --- cerebelo
_t('PURK', FS, -1, 'GABA', 40.0, 'intrinseca', 10.0, clase='purk', doc='célula de Purkinje')
_t('GOLGI', LTS, -1, 'GABA', 6.0, 'intrinseca', 3.0, clase='gaba', doc='célula de Golgi')
_t('MLI', FS, -1, 'GABA', 12.0, clase='gaba', doc='interneurona de la capa molecular (estrellada/en cesta)')
_t('DCN', TCP, +1, 'glutamato', 25.0, 'intrinseca', 8.0, clase='dcn', doc='neurona de proyección de los núcleos cerebelosos profundos')
_t('DCN_NO', FS, -1, 'GABA', 10.0, 'intrinseca', 6.0, clase='gaba', doc='neurona nucleo-olivar (GABA)')
_t('IO', (0.02, 0.25, -65.0, 6.0), +1, 'glutamato', 1.0, 'intrinseca', 2.0, clase='io', doc='oliva inferior (origen de las fibras trepadoras)')
_t('GRANULO_CB', RS, +1, 'glutamato', 0.3, clase='granulo', doc='célula granulosa del cerebelo (simulada por eventos)')
# --- salidas
_t('MOTO', RS, 0, 'acetilcolina', 3.0, clase='moto', doc='motoneurona inferior (salida)')
_t('PREGANG', RS, 0, 'acetilcolina', 3.0, clase='pregang', doc='neurona preganglionar autónoma (salida)')
_t('NEUROEND', RS, 0, 'neurohormona', 2.0, 'intrinseca', 4.0, clase='neuroend', doc='neurona neuroendocrina (salida)')
_t('CRH', RS, 0, 'CRH', 2.0, 'intrinseca', 4.0, clase='crh', doc='neurona parvocelular de CRH (eje del estrés)')
_t('MAGNO', IB, 0, 'neurohormona', 2.0, 'intrinseca', 4.0, clase='mag', doc='neurona magnocelular (oxitocina / vasopresina)')
# --- entradas
_t('RECEPTOR', RS, +1, 'glutamato', 0.0, clase='', doc='neurona receptora (fuente de Poisson)')

MODO_DE_TIPO = {'RECEPTOR': 'fuente', 'GRANULO_CB': 'eventos'}


# --------------------------------------------------------------------------
# Coordenadas MNI aproximadas (hemisferio izquierdo, mm)
# --------------------------------------------------------------------------
# Corteza: centroides de Julich-Brain v3.1 cuando hay área equivalente
# (04-funcional/05-atlas-julich-brain-ebrains.md); el resto, estimación.
MNI = {
    'm1': (-30, -22, 58), 'premotor': (-28, -8, 62), 'sma': (-6, -4, 58),
    'fef': (-32, 6, 52), 'broca': (-53, 22, 12), 'dlpfc': (-40, 36, 30),
    'dmpfc': (-8, 50, 38), 'vlpfc': (-42, 34, -8), 'ofc': (-24, 34, -18),
    'vmpfc': (-6, 48, -12), 'frontopolar': (-19, 64, -1), 'acc': (-5, 32, 14),
    'pcc': (-5, -48, 28), 'retrosplenial': (-8, -50, 8),
    'entorhinal': (-23, -15, -32), 'parahippocampal': (-27, -39, -13),
    's1': (-42, -26, 52), 'operculum': (-51, -23, 19), 'spl': (-20, -60, 63),
    'precuneus': (-6, -62, 44), 'smg': (-58, -38, 36), 'angular': (-50, -63, 39),
    'a1': (-47, -19, 9), 'stg': (-60, -14, 2), 'wernicke': (-58, -44, 16),
    'mtg': (-60, -30, -10), 'itg': (-52, -32, -24), 'fusiform': (-38, -56, -18),
    'temporal_pole': (-40, 12, -32), 'v1': (-8, -86, 1), 'v2v3': (-14, -92, 10),
    'v4': (-27, -79, -13), 'v5mt': (-43, -75, 1), 'visual_assoc': (-30, -84, 20),
    'insula_ant': (-34, 18, 2), 'insula_post': (-37, -19, 5),
    # profundas
    'caudate': (-14, 14, 6), 'putamen': (-28, 1, 1), 'gpe': (-22, -3, -1),
    'gpi': (-18, -5, -3), 'accumbens': (-9, 9, -9), 'subthalamic': (-11, -13, -10),
    'substantia_nigra': (-9, -19, -15), 'claustrum': (-35, -1, 2),
    'basal_forebrain': (-21, -4, -10), 'septum': (-4, 4, -9),
    'th_anterior': (-6, -10, 15), 'th_md': (-6, -19, 7), 'th_vavl': (-13, -10, 5),
    'th_vp': (-18, -24, 2), 'th_lp': (-17, -29, 12), 'th_pulvinar': (-13, -32, 4),
    'th_lgn': (-24, -24, -8), 'th_mgn': (-16, -27, -6),
    'th_intralaminar': (-9, -22, -2), 'th_reticular': (-25, -24, 5),
    'hypothalamus': (-4, -6, -8), 'mammillary': (-3, -9, -12),
    'pituitary': (0, 2, -28), 'pineal': (0, -32, 2),
    'hippocampus': (-28, -20, -19), 'amygdala': (-24, -4, -19),
    'habenula': (-4, -26, 2),
    'midbrain': (-6, -26, -12), 'pons': (-6, -28, -35), 'medulla': (-4, -40, -52),
    'superior_colliculus': (-5, -33, -7), 'inferior_colliculus': (-5, -34, -13),
    'red_nucleus': (-4, -19, -11), 'vta': (-2, -21, -16),
    'locus_coeruleus': (-4, -30, -30), 'raphe': (0, -27, -16), 'ppn': (-5, -27, -23),
    'inferior_olive': (-5, -24, -56),
    'cb_anterior': (-18, -46, -24), 'cb_posterior': (-30, -66, -38),
    'cb_vermis': (-3, -62, -22), 'cb_flocculonodular': (-20, -35, -45),
    'dentate': (-17, -58, -37), 'interposed': (-9, -57, -30), 'fastigial': (-5, -55, -29),
    # fuera del atlas
    'olfactory_bulb': (-6, 38, -22), 'piriform': (-22, 6, -18),
    'medula_espinal': (-4, -44, -78), 'retina': (-32, 60, -38),
    'coclea': (-38, -22, -38), 'periferia': (-4, -44, -90),
}

REGIONES_EXTRA = {
    'th_intralaminar': 'núcleos intralaminares y de la línea media del tálamo (no separados en el atlas)',
    'th_reticular': 'núcleo reticular del tálamo (no separado en el atlas)',
    'habenula': 'habénula (epitálamo; descrita en 01-anatomia/04, sin malla propia en el atlas)',
    'olfactory_bulb': 'bulbo olfatorio (par craneal I en el atlas)',
    'piriform': 'corteza piriforme / olfatoria primaria',
    'medula_espinal': 'interfaz medular (motoneuronas y preganglionares; fuera del encéfalo)',
    'retina': 'retina (receptores visuales)',
    'coclea': 'oído interno (cóclea y laberinto vestibular)',
    'periferia': 'receptores periféricos somáticos y viscerales',
}


# --------------------------------------------------------------------------
# Poblaciones y proyecciones
# --------------------------------------------------------------------------
@dataclass
class Poblacion:
    nombre: str
    tipo: str
    n: float                 # neuronas a escala 1 (o peso, si es ajustable)
    region: str              # id del atlas
    hemisferio: str          # 'I', 'D' o 'M' (línea media)
    mni: tuple
    rol: str = 'interna'     # 'interna' | 'entrada' | 'salida'
    modo: str = 'dinamica'   # 'dinamica' | 'fuente' | 'eventos'
    division: str = 'resto'  # 'corteza' | 'cerebelo' | 'resto'
    grupos: list = None      # nombres de los grupos topográficos (tamaños iguales)
    forma: str = 'hoja'      # 'hoja' (2D) | 'linea' (1D) | 'columna' (un grupo = una columna)
    n_min: int = 6
    cap_e: int = 0           # tope fijo de entradas excitadoras (0 = automático)
    cap_i: int = 0
    ajustable: str = ''      # 'corteza' | 'cerebelo' (reciben el resto del presupuesto)
    tasa: float = None       # tasa objetivo propia (si difiere del tipo)
    homeostasis: float = 1.0  # velocidad de su homeostasis en el adulto (1 = la de la red; <1 = más lenta:
                              # poblaciones reguladoras que deben sostener una respuesta durante horas)
    doc: str = ''
    via: str = ''            # nervio / tracto de entrada o salida (documentación)
    extra: dict = field(default_factory=dict)


@dataclass
class Proyeccion:
    origen: str
    destino: str
    k: float                 # grado de entrada objetivo por neurona destino
    canal: str = None        # 'exc' | 'inh' | 'inh_lenta' | 'nmda' | 'trepadora' | 'contraria'
    regla: str = None        # 'fija' | 'stdp' | 'da' | 'cerebelo' | 'cerebelo_signo' | 'inh'
    w: float = None          # peso máximo (o peso fijo)
    w0: float = None         # peso inicial de una sinapsis nueva
    sigma: float = 0.15      # dispersión topográfica (>=1: uniforme)
    o: tuple = (0.0, 1.0)    # subintervalo del eje principal del origen
    d: tuple = (0.0, 1.0)    # subintervalo del eje principal del destino
    via: str = ''            # tracto (id del atlas) o descripción
    vigor: float = 0.25      # fracción del déficit que se intenta cubrir por ciclo
    eta: float = None        # tasa de aprendizaje
    hebb: bool = None        # crecimiento dependiente de coactividad
    retardo: int = None      # ms (None: por distancia, hasta 40; puesto a mano puede ser mayor: el anillo de espigas se alarga)
    unico: bool = False      # como mucho una sinapsis de esta clase por destino
    sobre: float = None      # sobreproducción transitoria (fracción sobre k)
    plazo: int = None        # ms (reglas del cerebelo): lo que espera cada espiga de la fibra paralela antes de mirar si llegó la
                             # trepadora.  Cuenta más la que llega al final de ese plazo; de media, 50 ms antes (None: 80)


class Genoma:
    def __init__(self):
        self.pobs = {}
        self.proys = []
        self.quimica = None

    # ------------------------------------------------------------------
    def pob(self, nombre, tipo, n, region, mni=None, **kw):
        """Declara una población.  Si el nombre contiene {h} se crean las dos
        hemisféricas (I y D, con la coordenada x reflejada)."""
        if tipo not in TIPOS:
            raise KeyError(f'tipo desconocido: {tipo}')
        base = mni if mni is not None else MNI[region]
        modo = MODO_DE_TIPO.get(tipo, 'dinamica')
        if modo == 'fuente':
            kw.setdefault('rol', 'entrada')
        hemis = ('I', 'D') if '{h}' in nombre else ('M',)
        creadas = []
        for h in hemis:
            nom = nombre.format(h=h)
            if nom in self.pobs:
                raise KeyError(f'población duplicada: {nom}')
            x, y, z = base
            if h == 'D':
                x = -x
            elif h == 'M':
                x = 0
            self.pobs[nom] = Poblacion(nom, tipo, n, region, h, (x, y, z),
                                       modo=modo, **kw)
            creadas.append(nom)
        return creadas

    # ------------------------------------------------------------------
    def con(self, origen, destino, k, lat=None, **kw):
        """Declara una proyección permitida.  {h} = mismo hemisferio,
        {c} = hemisferio contrario.  `lat` = factor por hemisferio de origen."""
        if k is None or k <= 0:
            return
        if '{' in origen or '{' in destino:
            for h, c in HEMIS:
                kk = k * (lat.get(h, 1.0) if lat else 1.0)
                self.proys.append(Proyeccion(origen.format(h=h, c=c),
                                             destino.format(h=h, c=c), kk, **kw))
        else:
            self.proys.append(Proyeccion(origen, destino, k, **kw))

    # ------------------------------------------------------------------
    def resolver(self):
        """Completa los valores por omisión de cada proyección y valida."""
        errores = []
        for pr in self.proys:
            if pr.origen not in self.pobs:
                errores.append(f'origen inexistente: {pr.origen} -> {pr.destino}')
                continue
            if pr.destino not in self.pobs:
                errores.append(f'destino inexistente: {pr.origen} -> {pr.destino}')
                continue
            to = TIPOS[self.pobs[pr.origen].tipo]
            td = self.pobs[pr.destino]
            if td.modo == 'fuente':
                errores.append(f'una fuente no puede recibir sinapsis: {pr.destino}')
            if pr.canal is None:
                if to.signo > 0:
                    pr.canal = 'exc'
                elif to.signo < 0:
                    pr.canal = 'inh_lenta' if to.nombre == 'LAMP5' else 'inh'
                else:
                    errores.append(f'{pr.origen} ({to.nombre}) actúa por volumen: no admite sinapsis')
                    continue
            inhib = pr.canal in ('inh', 'inh_lenta')
            if pr.regla is None:
                pr.regla = 'inh' if pr.canal == 'inh' else ('fija' if inhib else 'stdp')
            if td.modo == 'eventos' and pr.regla != 'fija':
                pr.regla = 'fija'
            if pr.w is None:
                pr.w = {'exc': 0.06, 'inh': 0.15, 'inh_lenta': 0.02,
                        'nmda': 0.02, 'trepadora': 1.0, 'contraria': 1.0}[pr.canal]
            if pr.w0 is None:
                pr.w0 = {'fija': 1.0, 'stdp': 0.3, 'da': 0.35, 'cerebelo': 0.5,
                         'cerebelo_signo': 0.5, 'inh': 0.3}[pr.regla] * pr.w
            if pr.eta is None:
                pr.eta = {'fija': 0.0, 'stdp': 0.05, 'da': 0.02, 'cerebelo': 0.2,
                          'cerebelo_signo': 0.2, 'inh': 0.03}[pr.regla]
            if pr.hebb is None:
                pr.hebb = pr.regla in ('stdp', 'da')
            if pr.sobre is None:
                pr.sobre = 0.1 if pr.regla == 'fija' else 0.35
        if errores:
            raise ValueError('Genoma inválido:\n  ' + '\n  '.join(errores[:60]))
        return self

    # ------------------------------------------------------------------
    def buscar(self, patron):
        """Nombres de población que casan con un patrón tipo shell."""
        import fnmatch
        return [n for n in self.pobs if fnmatch.fnmatchcase(n, patron)]
