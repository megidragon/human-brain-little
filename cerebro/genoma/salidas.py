# -*- coding: utf-8 -*-
"""
Neuronas de salida (efectoras).

Son neuronas dinámicas normales cuyo axón sale del sistema nervioso central:
motoneuronas (pares craneales motores y médula), neuronas preganglionares
autónomas y neuronas neuroendocrinas.  Su tasa de disparo ES la salida de la
red; se lee con `Simulador.leer_salidas()`.

El sufijo I / D es el lado del cuerpo que mueven o inervan.

Fuente: 01-anatomia/05-tronco-cerebelo.md (núcleos de los pares craneales,
vías descendentes), 01-anatomia/04-estructuras-subcorticales.md (hipotálamo e
hipófisis) y 04-funcional/03-sistemas-funcionales.md (sistema motor).
"""

# orden somatotópico (de medial a lateral en el homúnculo): pie -> mano
SEGMENTOS = ['dedos_pie', 'tobillo', 'rodilla', 'cadera', 'tronco', 'cuello',
             'hombro', 'codo', 'muneca', 'dedos_mano']
MUSCULOS = [f'{s}_{m}' for s in SEGMENTOS for m in ('flexor', 'extensor')]
OJO_III = ['recto_superior', 'recto_inferior', 'recto_medial', 'oblicuo_inferior',
           'elevador_parpado']
SIMPATICO = ['dilatacion_pupilar', 'cardioacelerador', 'vasoconstriccion', 'sudoracion',
             'medula_adrenal', 'termogenesis']


def poblaciones(G):
    def sal(nombre, tipo, n, region, via, doc, grupos=None, forma='columna', mni=None, **kw):
        G.pob(nombre, tipo, n, region, mni=mni, rol='salida', grupos=grupos,
              forma=forma if grupos else 'linea', via=via, doc=doc, n_min=4, **kw)

    # ---------------- pares craneales motores ----------------
    # Las motoneuronas oculares son tónicas (su tasa codifica la posición del ojo): reposan más alto que las
    # del resto del cuerpo, en el tramo empinado de la curva tasa -> fuerza, para que agonista y antagonista
    # puedan desequilibrarse en los dos sentidos.  6 Hz es un valor elegido (las reales pasan de 50 Hz).
    sal('sal.ocular.{h}.III', 'MOTO', 120, 'midbrain', 'cn3',
        'núcleo oculomotor: músculos extraoculares y elevador del párpado', OJO_III, tasa=6.0)
    sal('sal.ocular.{h}.IV', 'MOTO', 24, 'midbrain', 'cn4',
        'núcleo troclear: oblicuo superior (el nervio decusa: mueve el ojo contrario)', tasa=6.0)
    sal('sal.ocular.{h}.VI', 'MOTO', 32, 'pons', 'cn6',
        'núcleo abducens: recto lateral (abducción del ojo de ese lado)', tasa=6.0)
    sal('sal.masticacion.{h}.V', 'MOTO', 80, 'pons', 'cn5',
        'núcleo motor del trigémino: músculos de la masticación',
        ['cierre_mandibula', 'apertura_mandibula'])
    sal('sal.facial.{h}.VII', 'MOTO', 120, 'pons', 'cn7',
        'núcleo motor del facial: mímica (la mitad superior recibe corteza bilateral)',
        ['cara_superior', 'cara_inferior'])
    sal('sal.faringe.{h}.ambiguo', 'MOTO', 80, 'medulla', 'cn9/cn10',
        'núcleo ambiguo: faringe y laringe (deglución y fonación)', ['faringe', 'laringe'])
    sal('sal.cuello.{h}.XI', 'MOTO', 60, 'medula_espinal', 'cn11',
        'núcleo del accesorio: esternocleidomastoideo y trapecio',
        ['esternocleidomastoideo', 'trapecio'])
    sal('sal.lengua.{h}.XII', 'MOTO', 80, 'medulla', 'cn12',
        'núcleo del hipogloso: musculatura de la lengua', ['protrusion', 'retraccion'])
    # ---------------- médula espinal ----------------
    sal('sal.medular.{h}.motoneuronas', 'MOTO', 800, 'medula_espinal', 'cst',
        'motoneuronas alfa del asta anterior, un par flexor/extensor por segmento '
        'corporal, en orden somatotópico', MUSCULOS)
    sal('sal.respiracion.{h}.frenico', 'MOTO', 40, 'medula_espinal', 'nervio frénico',
        'motoneuronas frénicas (diafragma)')
    # ---------------- sistema nervioso autónomo ----------------
    sal('sal.auto.{h}.edinger_westphal', 'PREGANG', 32, 'midbrain', 'cn3',
        'núcleo de Edinger-Westphal (parasimpático): pupila y cristalino',
        ['constriccion_pupilar', 'acomodacion'])
    sal('sal.auto.{h}.salivatorio', 'PREGANG', 48, 'pons', 'cn7/cn9',
        'núcleos salivatorios superior e inferior (parasimpático)',
        ['lagrimal', 'salival_submandibular', 'salival_parotida'])
    sal('sal.auto.{h}.vago_dorsal', 'PREGANG', 80, 'medulla', 'cn10',
        'núcleo motor dorsal del vago (parasimpático visceral)',
        ['motilidad_gastrica', 'secrecion_digestiva'])
    sal('sal.auto.{h}.vago_cardiaco', 'PREGANG', 32, 'medulla', 'cn10',
        'neuronas cardioinhibidoras del núcleo ambiguo (bradicardia)')
    sal('sal.auto.{h}.simpatico', 'PREGANG', 144, 'medula_espinal', 'columna intermediolateral',
        'neuronas preganglionares simpáticas de la médula toracolumbar', SIMPATICO,
        homeostasis=0.0)        # sostiene el tono que le piden sin acostumbrarse (ver TERMOSTATO en subcortical.py)
    sal('sal.auto.{h}.sacro', 'PREGANG', 24, 'medula_espinal', 'parasimpático sacro',
        'neuronas preganglionares sacras (micción y defecación)')
    # ---------------- salida neuroendocrina (hipotálamo -> hipófisis) ----------------
    H = (-4, -4, -10)
    sal('sal.endo.{h}.CRH', 'CRH', 40, 'hypothalamus', 'eminencia media',
        'neuronas parvocelulares de CRH del núcleo paraventricular: eje '
        'hipotálamo-hipófiso-adrenal (cortisol)', mni=H)
    sal('sal.endo.{h}.TRH', 'NEUROEND', 24, 'hypothalamus', 'eminencia media',
        'neuronas de TRH (eje tiroideo)', mni=H)
    sal('sal.endo.{h}.GnRH', 'NEUROEND', 24, 'hypothalamus', 'eminencia media',
        'neuronas de GnRH del área preóptica (eje gonadal)', mni=H)
    sal('sal.endo.{h}.GHRH', 'NEUROEND', 24, 'hypothalamus', 'eminencia media',
        'neuronas de GHRH del arcuato (hormona del crecimiento)', mni=H)
    sal('sal.endo.{h}.somatostatina', 'NEUROEND', 24, 'hypothalamus', 'eminencia media',
        'neuronas de somatostatina periventriculares (frenan la GH)', mni=H)
    sal('sal.endo.{h}.TIDA', 'NEUROEND', 24, 'hypothalamus', 'eminencia media',
        'neuronas dopaminérgicas tuberoinfundibulares (A12): inhiben la prolactina', mni=H)
    sal('sal.endo.{h}.vasopresina', 'MAGNO', 48, 'hypothalamus', 'neurohipófisis',
        'neuronas magnocelulares de vasopresina (supraóptico y paraventricular)', mni=H)
    sal('sal.endo.{h}.oxitocina', 'MAGNO', 48, 'hypothalamus', 'neurohipófisis',
        'neuronas magnocelulares de oxitocina (supraóptico y paraventricular)', mni=H)
    sal('sal.endo.M.pineal', 'NEUROEND', 48, 'pineal', 'glándula pineal',
        'salida pineal (melatonina); activa en oscuridad')
