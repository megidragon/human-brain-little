# -*- coding: utf-8 -*-
"""
Experimento 2 · Comunicación entre secciones: batería de estímulos.

    python experimentos/estimulos.py [escala] [ensayos]

Sobre el cerebro adulto (con el cableado, el aprendizaje y la homeostasis
congelados) se activa un grupo de neuronas receptoras, o se inyecta corriente
en una población interna, y se mide cómo cambia la actividad en el resto.
Cada lectura lleva la predicción que se deduce de la anatomía documentada
(↑ sube, ↓ baja, = control que no debería cambiar) y se comprueba con ensayos
repetidos (t de Student pareada entre la línea base y el estímulo).

Las sinapsis las creó la propia red durante el desarrollo: lo que se comprueba
es que el cableado autoorganizado transmite la señal por las vías previstas.
"""
import sys
import time
from collections import OrderedDict

from comun import argumentos, ensayos, escribir, guardar_json, preparar, tabla, veredicto


def bateria(c):
    E, R, I = c.estimular, c.reposo, c.corriente
    T = []

    def prueba(titulo, nota, on, off, lecturas, quimica=(), lento=False):
        T.append(dict(titulo=titulo, nota=nota, on=on, off=off, lecturas=lecturas, quimica=quimica, lento=lento))

    def inyecta(patron, corriente=4.0):
        return (lambda: I(patron, corriente)), (lambda: I(patron, 0.0))

    # ------------------------------------------------------------------ sentidos
    prueba('Visión: hemicampo visual izquierdo',
           'Se activan la hemirretina nasal del ojo izquierdo y la temporal del derecho (las dos «ven» el campo '
           'izquierdo). Por el cruce parcial del quiasma todo debe llegar al hemisferio **derecho**.',
           lambda: E('ent.retina.I.nasal ent.retina.D.temporal'), R, [
               ('geniculado lateral derecho', 'tal.lgn.D.TC', None, '+'),
               ('geniculado lateral izquierdo (control)', 'tal.lgn.I.TC', None, '0'),
               ('colículo superior derecho', 'mes.cs.D.superficial', None, '+'),
               ('V1 derecha · capa 4', 'ctx.v1.D.L4', None, '+'),
               ('V1 derecha · capas 2/3', 'ctx.v1.D.L23_IT', None, '+'),
               ('V1 derecha · interneuronas PV', 'ctx.v1.D.PV', None, '+'),
               ('V2/V3 derecha · capa 4', 'ctx.v2v3.D.L4', None, '+'),
               ('V4 derecha · capa 4', 'ctx.v4.D.L4', None, '+'),
               ('V5/MT derecha · capa 4', 'ctx.v5mt.D.L4', None, '+'),
               ('pulvinar derecho', 'tal.pulvinar.D.TC', None, '+'),
               ('V1 izquierda · capa 4 (control)', 'ctx.v1.I.L4', None, '0'),
           ])
    prueba('Mirada refleja: luz en el hemicampo izquierdo',
           'El colículo superior derecho (que ve el campo izquierdo) excita a las neuronas de ráfaga de la formación '
           'reticular pontina paramediana izquierda: se contraen el recto lateral del ojo izquierdo (VI) y, por el '
           'fascículo longitudinal medial, el recto medial del derecho (III). Los dos ojos giran a la izquierda.',
           lambda: E('ent.retina.I.nasal ent.retina.D.temporal', grupo='ON'), R, [
               ('colículo superior derecho · capas profundas', 'mes.cs.D.profundo', None, '+'),
               ('FRPP izquierda · neuronas de ráfaga', 'pon.frpp.I.exc', None, '+'),
               ('FRPP derecha · neuronas de ráfaga', 'pon.frpp.D.exc', None, '-'),
               ('abducens izquierdo (recto lateral)', 'sal.ocular.I.VI', None, '+'),
               ('oculomotor derecho · recto medial', 'sal.ocular.D.III', 'recto_medial', '+'),
               ('abducens derecho (antagonista)', 'sal.ocular.D.VI', None, '-'),
               ('oculomotor izquierdo · recto medial (antagonista)', 'sal.ocular.I.III', 'recto_medial', '-'),
           ])
    prueba('Luz en el ojo izquierdo (células con melanopsina)',
           'Reflejo fotomotor directo y consensual (las dos pupilas se contraen) y vía retinohipotalámica: la luz '
           'activa el núcleo supraquiasmático, que frena la pineal (melatonina).',
           lambda: E('ent.retina.I.iprgc'), R, [
               ('pretecto izquierdo', 'mes.pretecto.I.glu', None, '+'),
               ('pretecto derecho', 'mes.pretecto.D.glu', None, '+'),
               ('Edinger-Westphal izquierdo (pupila)', 'sal.auto.I.edinger_westphal', None, '+'),
               ('Edinger-Westphal derecho (consensual)', 'sal.auto.D.edinger_westphal', None, '+'),
               ('núcleo supraquiasmático', 'hpt.scn.*.GABA', None, '+'),
               ('pineal (melatonina)', 'sal.endo.M.pineal', None, '-'),
           ])
    prueba('Audición: oído izquierdo',
           'La vía auditiva se hace bilateral desde la oliva superior, con predominio contralateral.',
           lambda: E('ent.coclea.I.ganglio_espiral'), R, [
               ('núcleo coclear izquierdo', 'pon.coclear.I.glu', None, '+'),
               ('núcleo coclear derecho (control)', 'pon.coclear.D.glu', None, '0'),
               ('oliva superior izquierda', 'pon.oliva_sup.I.glu', None, '+'),
               ('oliva superior derecha', 'pon.oliva_sup.D.glu', None, '+'),
               ('colículo inferior derecho', 'mes.ci.D.glu', None, '+'),
               ('colículo inferior izquierdo', 'mes.ci.I.glu', None, '+'),
               ('geniculado medial derecho', 'tal.mgn.D.TC', None, '+'),
               ('A1 derecha · capa 4', 'ctx.a1.D.L4', None, '+'),
               ('A1 izquierda · capa 4', 'ctx.a1.I.L4', None, '+'),
               ('giro temporal superior derecho · capa 4', 'ctx.stg.D.L4', None, '+'),
           ])
    prueba('Tacto: mano izquierda',
           'Columna dorsal → núcleo cuneiforme del mismo lado → cruce en el bulbo (lemnisco medial) → VPL y S1 '
           '**derechos**.',
           lambda: E('ent.tacto.I.cuerpo', grupo='mano'), R, [
               ('núcleo cuneiforme izquierdo', 'bul.cuneiforme.I.glu', None, '+'),
               ('núcleo grácil izquierdo (pierna; control)', 'bul.gracil.I.glu', None, '0'),
               ('VPL derecho · mitad del brazo y la mano', 'tal.vpl.D.TC', (0.5, 1.0), '+'),
               ('VPL derecho · mitad de la pierna (control)', 'tal.vpl.D.TC', (0.0, 0.5), '0'),
               ('VPL izquierdo (control)', 'tal.vpl.I.TC', None, '0'),
               ('S1 derecha · capa 4 · zona de la mano', 'ctx.s1.D.L4', (0.5, 0.7), '+'),
               ('S1 derecha · capas 2/3 · zona de la mano', 'ctx.s1.D.L23_IT', (0.5, 0.7), '+'),
               ('S1 derecha · capa 4 · zona de la pierna (control)', 'ctx.s1.D.L4', (0.0, 0.25), '0'),
               ('S1 izquierda · capa 4 (control)', 'ctx.s1.I.L4', None, '0'),
           ])
    prueba('Dolor: hemicuerpo izquierdo',
           'Vía espinotalámica cruzada, con sus ramas medial (intralaminares), mesencefálica (sustancia gris '
           'periacueductal) y parabraquial; señal aversiva: sube la noradrenalina, la habénula frena la dopamina.',
           lambda: E('ent.dolor.I.cuerpo'), R, [
               ('VPL derecho', 'tal.vpl.D.TC', None, '+'),
               ('intralaminares derechos', 'tal.il.D.TC', None, '+'),
               ('sustancia gris periacueductal derecha', 'mes.pag.D.glu', None, '+'),
               ('parabraquial derecho', 'pon.pb.D.glu', None, '+'),
               ('locus coeruleus (noradrenalina)', 'pon.lc.*.NA', None, '+'),
               ('habénula lateral derecha', 'epi.habenula.D.lateral', None, '+'),
               ('amígdala central lateral derecha', 'amg.cel.D.GABA', None, '+'),
               ('ATV · neuronas de dopamina (derecha)', 'gb.vta.D.DA', None, '-'),
               ('neuronas de CRH (eje del estrés)', 'sal.endo.*.CRH', None, '+'),
               ('preganglionares simpáticas', 'sal.auto.*.simpatico', None, '+'),
           ], quimica=[
               ('noradrenalina en la corteza (nivel)', 'NA', 'dlpfc', '+'),
               ('dopamina en el accumbens (nivel)', 'DA', 'accumbens', '-'),
               ('opioides en la periferia / asta dorsal (nivel)', 'OPI', 'periferia', '+'),
           ])
    prueba('Reflejo de retirada: dolor en la mano izquierda',
           'Arco medular: los nociceptores excitan a las interneuronas del asta, que contraen los flexores de ese '
           'brazo e inhiben a sus extensores. No pasa por el encéfalo; la pierna y el otro brazo no se mueven.',
           lambda: E('ent.dolor.I.cuerpo', grupo='mano'), R, [
               ('interneuronas flexoras del asta izquierda', 'med.asta.I.flexora', None, '+'),
               ('interneuronas inhibidoras del asta izquierda', 'med.asta.I.inhibidora', None, '+'),
               ('flexor del hombro izquierdo', 'sal.medular.I.motoneuronas', 'hombro_flexor', '+'),
               ('flexor del codo izquierdo', 'sal.medular.I.motoneuronas', 'codo_flexor', '+'),
               ('flexor de la muñeca izquierda', 'sal.medular.I.motoneuronas', 'muneca_flexor', '+'),
               ('extensor del codo izquierdo', 'sal.medular.I.motoneuronas', 'codo_extensor', '-'),
               ('flexor de la rodilla izquierda (control)', 'sal.medular.I.motoneuronas', 'rodilla_flexor', '0'),
               ('flexor del codo derecho (control)', 'sal.medular.D.motoneuronas', 'codo_flexor', '0'),
           ])
    prueba('Reflejo de retirada: dolor en el pie izquierdo',
           'La pierna dolorida se flexiona y, por el reflejo de extensión cruzada, la contraria se extiende para '
           'sostener el cuerpo.',
           lambda: E('ent.dolor.I.cuerpo', grupo='pie'), R, [
               ('flexor de la rodilla izquierda', 'sal.medular.I.motoneuronas', 'rodilla_flexor', '+'),
               ('flexor de la cadera izquierda', 'sal.medular.I.motoneuronas', 'cadera_flexor', '+'),
               ('extensor de la rodilla izquierda', 'sal.medular.I.motoneuronas', 'rodilla_extensor', '-'),
               ('extensor de la rodilla derecha (extensión cruzada)', 'sal.medular.D.motoneuronas', 'rodilla_extensor', '+'),
               ('flexor del codo izquierdo (control)', 'sal.medular.I.motoneuronas', 'codo_flexor', '0'),
           ])
    prueba('Gusto dulce',
           'El dulce es una recompensa innata: núcleo del tracto solitario → hipotálamo lateral y pedunculopontino '
           '→ ráfaga de las neuronas de dopamina; además, reflejo salival y deglución (el generador del bulbo '
           'contrae la faringe).',
           lambda: E('ent.gusto.*.ganglios', grupo='dulce'), R, [
               ('núcleo del tracto solitario (gustativo)', 'bul.nts.*.gustativo', None, '+'),
               ('tálamo gustativo (VPMpc)', 'tal.vpmpc.*.TC', None, '+'),
               ('ínsula posterior · capa 4', 'ctx.insula_post.*.L4', None, '+'),
               ('hipotálamo lateral', 'hpt.lh.*.glu', None, '+'),
               ('ATV · neuronas de dopamina', 'gb.vta.*.DA', None, '+'),
               ('SNc · neuronas de dopamina', 'gb.snc.*.DA', None, '+'),
               ('núcleos salivatorios', 'sal.auto.*.salivatorio', None, '+'),
               ('generador de la deglución', 'bul.deglucion.*.glu', None, '+'),
               ('núcleo ambiguo · faringe', 'sal.faringe.*.ambiguo', 'faringe', '+'),
               ('hipogloso · retracción de la lengua', 'sal.lengua.*.XII', 'retraccion', '+'),
           ], quimica=[
               ('dopamina en el accumbens (nivel)', 'DA', 'accumbens', '+'),
               ('dopamina en el putamen (nivel)', 'DA', 'putamen', '+'),
           ])
    prueba('Gusto amargo',
           'El amargo es aversivo: activa la habénula lateral y el núcleo rostromedial tegmental (el «freno» de la '
           'dopamina). No dispara la deglución.',
           lambda: E('ent.gusto.*.ganglios', grupo='amargo'), R, [
               ('núcleo del tracto solitario (gustativo)', 'bul.nts.*.gustativo', None, '+'),
               ('habénula lateral', 'epi.habenula.*.lateral', None, '+'),
               ('núcleo rostromedial tegmental', 'mes.rmtg.*.GABA', None, '+'),
               ('amígdala central lateral', 'amg.cel.*.GABA', None, '+'),
               ('ATV · neuronas de dopamina', 'gb.vta.*.DA', None, '-'),
               ('generador de la deglución (control)', 'bul.deglucion.*.glu', None, '0'),
           ], quimica=[('dopamina en el accumbens (nivel)', 'DA', 'accumbens', '-')])
    prueba('Olfato: fosa nasal izquierda',
           'Única vía sensorial que llega a la corteza sin pasar por el tálamo, y sin cruzar.',
           lambda: E('ent.olfato.I.orn'), R, [
               ('bulbo olfatorio izquierdo (mitrales)', 'olf.bulbo.I.mitral', None, '+'),
               ('bulbo olfatorio derecho (control)', 'olf.bulbo.D.mitral', None, '0'),
               ('corteza piriforme izquierda', 'olf.piriforme.I.pir', None, '+'),
               ('amígdala corticomedial izquierda', 'amg.come.I.glu', None, '+'),
               ('corteza entorrinal izquierda · capas 2/3', 'ctx.entorhinal.I.L23_IT', None, '+'),
               ('corteza orbitofrontal izquierda · capas 2/3', 'ctx.ofc.I.L23_IT', None, '+'),
           ])
    prueba('Equilibrio: canal semicircular horizontal izquierdo',
           'Reflejo vestíbulo-ocular (arco de tres neuronas): girar la cabeza a la izquierda mueve los ojos a la '
           'derecha — recto lateral derecho (VI) y recto medial izquierdo (III).',
           lambda: E('ent.vestibular.I.ganglio', grupo='canal_horizontal'), R, [
               ('núcleos vestibulares izquierdos', 'pon.vestibular.I.glu', None, '+'),
               ('abducens derecho (recto lateral)', 'sal.ocular.D.VI', None, '+'),
               ('oculomotor izquierdo · recto medial', 'sal.ocular.I.III', 'recto_medial', '+'),
               ('abducens izquierdo (control)', 'sal.ocular.I.VI', None, '0'),
               ('oculomotor izquierdo · recto superior (control)', 'sal.ocular.I.III', 'recto_superior', '0'),
           ])
    prueba('Equilibrio: órganos otolíticos izquierdos',
           'Tracto vestibuloespinal lateral: tono extensor antigravitatorio del mismo lado.',
           lambda: (E('ent.vestibular.I.ganglio', grupo='utriculo'), E('ent.vestibular.I.ganglio', grupo='saculo')), R, [
               ('núcleos vestibulares izquierdos', 'pon.vestibular.I.glu', None, '+'),
               ('motoneuronas izquierdas · extensor de la rodilla', 'sal.medular.I.motoneuronas', 'rodilla_extensor', '+'),
               ('motoneuronas izquierdas · flexor de la rodilla (control)', 'sal.medular.I.motoneuronas', 'rodilla_flexor', '0'),
               ('motoneuronas derechas · extensor de la rodilla (control)', 'sal.medular.D.motoneuronas', 'rodilla_extensor', '0'),
           ])
    # ------------------------------------------------------------------ medio interno
    prueba('Barorreceptores (presión arterial alta)',
           'Barorreflejo: núcleo del tracto solitario → vago cardiaco (frena el corazón) y, a través del bulbo '
           'ventrolateral caudal (inhibidor), freno del simpático.',
           lambda: E('ent.visceral.*.vago', grupo='barorreceptores'), R, [
               ('núcleo del tracto solitario (visceral)', 'bul.nts.*.visceral', None, '+'),
               ('vago cardiaco (cardioinhibidor)', 'sal.auto.*.vago_cardiaco', None, '+'),
               ('bulbo ventrolateral caudal (GABA)', 'bul.cvlm.*.GABA', None, '+'),
               ('bulbo ventrolateral rostral (presor)', 'bul.rvlm.*.glu', None, '-'),
               ('preganglionares simpáticas', 'sal.auto.*.simpatico', None, '-'),
           ])
    prueba('CO2 alto en sangre',
           'Los quimiorreceptores centrales aceleran el generador del ritmo respiratorio (complejo pre-Bötzinger).',
           lambda: E('ent.humoral.M.sensores', grupo='CO2_pH'), R, [
               ('complejo pre-Bötzinger', 'bul.prebotzinger.*.ritmo', None, '+'),
               ('motoneuronas frénicas (diafragma)', 'sal.respiracion.*.frenico', None, '+'),
               ('bulbo ventrolateral rostral', 'bul.rvlm.*.glu', None, '+'),
               ('locus coeruleus', 'pon.lc.*.NA', None, '+'),
               ('preganglionares simpáticas', 'sal.auto.*.simpatico', None, '+'),
           ])
    prueba('Hambre (grelina)',
           'La grelina activa las neuronas AgRP del arcuato, que inhiben a las POMC y al paraventricular; sube la '
           'orexina (búsqueda de comida) y la GHRH.',
           lambda: E('ent.humoral.M.sensores', grupo='grelina_hambre'), R, [
               ('arcuato · AgRP', 'hpt.arc.*.AgRP', None, '+'),
               ('arcuato · POMC', 'hpt.arc.*.POMC', None, '-'),
               ('orexina', 'hpt.lh.*.ORX', None, '+'),
               ('GHRH', 'sal.endo.*.GHRH', None, '+'),
               ('TRH (eje tiroideo)', 'sal.endo.*.TRH', None, '-'),
               ('paraventricular preautonómico', 'hpt.pvn.*.preauto', None, '-'),
           ])
    prueba('Saciedad (leptina)',
           'La leptina activa las neuronas POMC (anorexígenas), que estimulan el paraventricular y el eje tiroideo.',
           lambda: E('ent.humoral.M.sensores', grupo='leptina_saciedad'), R, [
               ('arcuato · POMC', 'hpt.arc.*.POMC', None, '+'),
               ('arcuato · AgRP (control)', 'hpt.arc.*.AgRP', None, '0'),
               ('TRH (eje tiroideo)', 'sal.endo.*.TRH', None, '+'),
               ('paraventricular preautonómico', 'hpt.pvn.*.preauto', None, '+'),
           ])
    prueba('Sed (osmolaridad alta)',
           'Los osmorreceptores de la lámina terminal activan el preóptico mediano y la secreción de vasopresina.',
           lambda: E('ent.humoral.M.sensores', grupo='osmolaridad'), R, [
               ('preóptico mediano', 'hpt.mnpo.*.glu', None, '+'),
               ('vasopresina', 'sal.endo.*.vasopresina', None, '+'),
               ('oxitocina', 'sal.endo.*.oxitocina', None, '+'),
               ('GHRH (control)', 'sal.endo.*.GHRH', None, '0'),
           ])
    prueba('Frío en la piel',
           'Termorregulación: el frío activa el hipotálamo dorsomedial, que excita al rafe pálido (premotor '
           'simpático de la termogénesis y la vasoconstricción cutánea) y al eje tiroideo.',
           lambda: E('ent.frio.*.piel'), R, [
               ('parabraquial', 'pon.pb.*.glu', None, '+'),
               ('hipotálamo dorsomedial', 'hpt.dmh.*.glu', None, '+'),
               ('rafe pálido', 'bul.rafe_palido.*.glu', None, '+'),
               ('bulbo ventrolateral rostral', 'bul.rvlm.*.glu', None, '+'),
               ('simpático · termogénesis', 'sal.auto.*.simpatico', 'termogenesis', '+'),
               ('simpático · vasoconstricción', 'sal.auto.*.simpatico', 'vasoconstriccion', '+'),
               ('simpático · sudoración (control)', 'sal.auto.*.simpatico', 'sudoracion', '0'),
               ('TRH (eje tiroideo)', 'sal.endo.*.TRH', None, '+'),
           ])
    prueba('Calor en la piel',
           'El calor activa el área preóptica medial: sus neuronas GABA frenan el dorsomedial y el rafe pálido '
           '(menos termogénesis, vasodilatación) y las excitadoras ordenan sudar.',
           lambda: E('ent.calor.*.piel'), R, [
               ('área preóptica medial (GABA)', 'hpt.mpo.*.GABA', None, '+'),
               ('área preóptica medial (excitadoras)', 'hpt.mpo.*.glu', None, '+'),
               ('hipotálamo dorsomedial', 'hpt.dmh.*.glu', None, '-'),
               ('rafe pálido', 'bul.rafe_palido.*.glu', None, '-'),
               ('simpático · termogénesis', 'sal.auto.*.simpatico', 'termogenesis', '-'),
               ('simpático · vasoconstricción', 'sal.auto.*.simpatico', 'vasoconstriccion', '-'),
               ('simpático · sudoración', 'sal.auto.*.simpatico', 'sudoracion', '+'),
           ])
    prueba('Temperatura central alta',
           'Los sensores de temperatura del preóptico disparan más: se frena la producción de calor, se dilatan '
           'los vasos de la piel y se suda.',
           lambda: E('ent.humoral.M.sensores', grupo='temperatura_central'), R, [
               ('área preóptica medial (GABA)', 'hpt.mpo.*.GABA', None, '+'),
               ('rafe pálido', 'bul.rafe_palido.*.glu', None, '-'),
               ('simpático · termogénesis', 'sal.auto.*.simpatico', 'termogenesis', '-'),
               ('simpático · vasoconstricción', 'sal.auto.*.simpatico', 'vasoconstriccion', '-'),
               ('simpático · sudoración', 'sal.auto.*.simpatico', 'sudoracion', '+'),
           ])
    prueba('Temperatura central baja, o fiebre',
           'Los sensores de temperatura callan (el cuerpo está por debajo del punto de ajuste: frío, o fiebre que '
           'lo ha subido). El preóptico deja de frenar al dorsomedial y al rafe pálido: producir y conservar calor.',
           lambda: E('ent.humoral.M.sensores', grupo='temperatura_central', hz=0.0), R, [
               ('área preóptica medial (GABA)', 'hpt.mpo.*.GABA', None, '-'),
               ('hipotálamo dorsomedial', 'hpt.dmh.*.glu', None, '+'),
               ('rafe pálido', 'bul.rafe_palido.*.glu', None, '+'),
               ('simpático · termogénesis', 'sal.auto.*.simpatico', 'termogenesis', '+'),
               ('simpático · vasoconstricción', 'sal.auto.*.simpatico', 'vasoconstriccion', '+'),
               ('simpático · sudoración', 'sal.auto.*.simpatico', 'sudoracion', '-'),
           ])
    # ------------------------------------------------------------------ motor
    on, off = inyecta('ctx.m1.I.L5_ET')
    prueba('Orden motora: corteza motora primaria izquierda',
           'Corriente en las piramidales de capa 5 de M1 izquierda. El tracto corticoespinal cruza en las pirámides '
           '(88 %): motoneuronas **derechas**. Las mismas neuronas informan al cerebelo contrario (vía pontina) y al '
           'estriado y al subtalámico (vía hiperdirecta) de su lado.',
           on, off, [
               ('M1 izquierda · capa 5 (estimulada)', 'ctx.m1.I.L5_ET', None, '+'),
               ('motoneuronas medulares derechas', 'sal.medular.D.motoneuronas', None, '+'),
               ('motoneuronas medulares izquierdas', 'sal.medular.I.motoneuronas', None, '?'),
               ('núcleos pontinos izquierdos (motores)', 'pon.np.I.motor', None, '+'),
               ('células de Golgi del cerebelo derecho (lóbulo anterior)', 'cbl.ant.D.golgi', None, '+'),
               ('células de Golgi del cerebelo izquierdo (control)', 'cbl.ant.I.golgi', None, '0'),
               ('núcleo interpuesto derecho', 'cbl.interpuesto.D.glu', None, '+'),
               ('putamen izquierdo · vía directa', 'gb.putamen.I.dMSN', None, '+'),
               ('subtalámico izquierdo', 'gb.stn.I.glu', None, '+'),
               ('núcleo rojo izquierdo', 'mes.rojo.I.magno', None, '?'),
               ('M1 derecha · capas 2/3 (cuerpo calloso)', 'ctx.m1.D.L23_IT', None, '?'),
           ])
    on, off = inyecta('gb.putamen.I.dMSN gb.caudate.I.dMSN', 5.0)
    prueba('Ganglios basales: vía directa',
           'Corriente en las neuronas espinosas D1 del putamen y el caudado izquierdos: inhiben la salida (el putamen '
           'al pálido interno, el caudado a la sustancia negra reticulada) y **desinhiben** el tálamo y el colículo.',
           on, off, [
               ('estriado dorsal izquierdo · dMSN (estimulado)', 'gb.putamen.I.dMSN gb.caudate.I.dMSN', None, '+'),
               ('globo pálido interno izquierdo', 'gb.gpi.I.GABA', None, '-'),
               ('sustancia negra reticulada izquierda', 'gb.snr.I.GABA', None, '-'),
               ('tálamo ventral lateral izquierdo', 'tal.vl.I.TC', None, '+'),
               ('tálamo ventral anterior izquierdo', 'tal.va.I.TC', None, '+'),
               ('tálamo mediodorsal izquierdo', 'tal.md.I.TC', None, '+'),
               ('colículo superior izquierdo (capas profundas)', 'mes.cs.I.profundo', None, '+'),
               ('tálamo ventral lateral derecho (control)', 'tal.vl.D.TC', None, '0'),
           ])
    on, off = inyecta('gb.putamen.I.iMSN', 5.0)
    prueba('Ganglios basales: vía indirecta',
           'Corriente en las neuronas espinosas D2 del putamen izquierdo: inhiben el pálido externo, que libera al '
           'subtalámico; sube la salida inhibidora y el tálamo motor se frena.',
           on, off, [
               ('putamen izquierdo · iMSN (estimulado)', 'gb.putamen.I.iMSN', None, '+'),
               ('globo pálido externo izquierdo', 'gb.gpe.I.GABA', None, '-'),
               ('subtalámico izquierdo', 'gb.stn.I.glu', None, '+'),
               ('globo pálido interno izquierdo', 'gb.gpi.I.GABA', None, '+'),
               ('tálamo ventral lateral izquierdo', 'tal.vl.I.TC', None, '-'),
           ])
    on, off = inyecta('pon.np.I.motor')
    prueba('Cerebelo: fibras musgosas (núcleos pontinos izquierdos)',
           'Las fibras pontocerebelosas cruzan: activan las granulosas del hemisferio cerebeloso **derecho**; las '
           'fibras paralelas excitan a las células de Purkinje y a las interneuronas.',
           on, off, [
               ('granulosas · lóbulo anterior derecho', 'cbl.ant.D.granulo', None, '+'),
               ('granulosas · lóbulo anterior izquierdo (control)', 'cbl.ant.I.granulo', None, '0'),
               ('células de Golgi derechas', 'cbl.ant.D.golgi', None, '+'),
               ('células de Golgi izquierdas (control)', 'cbl.ant.I.golgi', None, '0'),
               ('interneuronas moleculares derechas', 'cbl.ant.D.mli', None, '+'),
               ('células de Purkinje derechas', 'cbl.ant.D.purkinje', None, '?'),
               ('núcleo interpuesto derecho (colaterales musgosas)', 'cbl.interpuesto.D.glu', None, '+'),
               ('núcleo interpuesto izquierdo (control)', 'cbl.interpuesto.I.glu', None, '0'),
           ])
    on, off = inyecta('bul.oliva.I.IO', 3.0)
    prueba('Cerebelo: fibras trepadoras (oliva inferior izquierda)',
           'Cada célula de Purkinje recibe una sola fibra trepadora de la oliva contraria; sus colaterales excitan a '
           'los núcleos profundos, y estos devuelven inhibición a la oliva (bucle nucleo-olivar).',
           on, off, [
               ('oliva inferior izquierda (estimulada)', 'bul.oliva.I.IO', None, '+'),
               ('células de Purkinje derechas', 'cbl.*.D.purkinje', None, '+'),
               ('células de Purkinje izquierdas (control)', 'cbl.*.I.purkinje', None, '0'),
               ('núcleos profundos derechos (nucleo-olivares)', 'cbl.*.D.NO', None, '?'),
           ])
    # ------------------------------------------------------------------ límbico
    on, off = inyecta('ctx.entorhinal.I.L23_IT')
    prueba('Hipocampo y circuito de Papez (corteza entorrinal izquierda)',
           'Vía trisináptica (entorrinal → giro dentado → CA3 → CA1 → subículo) y salida por el fórnix a los cuerpos '
           'mamilares y al tálamo anterior.',
           on, off, [
               ('giro dentado', 'hip.dg.I.granulo', None, '+'),
               ('CA3', 'hip.ca3.I.pir', None, '+'),
               ('CA1', 'hip.ca1.I.pir', None, '+'),
               ('subículo', 'hip.sub.I.pir', None, '+'),
               ('cuerpos mamilares', 'hpt.mamilar.I.glu', None, '+'),
               ('tálamo anterior', 'tal.an.I.TC', None, '+'),
               ('cingulada posterior · capa 4', 'ctx.pcc.I.L4', None, '?'),
               ('CA1 derecho (control)', 'hip.ca1.D.pir', None, '?'),
           ])
    on, off = inyecta('hip.ca3.I.pir')
    prueba('Hipocampo: salida de CA3 izquierdo por el fórnix',
           'La salida del hipocampo sin pasar por la vía perforante: se estimula CA3 directamente y se sigue la señal '
           'por las colaterales de Schaffer → CA1 → subículo → fórnix → cuerpos mamilares → tálamo anterior, '
           'septum lateral y, por la comisura del fórnix, el hipocampo contrario.',
           on, off, [
               ('CA1', 'hip.ca1.I.pir', None, '+'),
               ('subículo', 'hip.sub.I.pir', None, '+'),
               ('cuerpos mamilares', 'hpt.mamilar.I.glu', None, '+'),
               ('tálamo anterior', 'tal.an.I.TC', None, '+'),
               ('septum lateral', 'prb.septum.I.lateral', None, '+'),
               ('CA1 derecho (comisura del fórnix)', 'hip.ca1.D.pir', None, '+'),
               ('cingulada posterior · capa 4', 'ctx.pcc.I.L4', None, '?'),
           ])
    on, off = inyecta('amg.bla.I.pir')
    prueba('Amígdala basolateral izquierda',
           'Salida de la amígdala: núcleo central (respuestas autónomas y defensivas), estriado ventral e '
           'hipotálamo.',
           on, off, [
               ('amígdala central lateral', 'amg.cel.I.GABA', None, '+'),
               ('amígdala central medial (recibe excitación e inhibición)', 'amg.cem.I.GABA', None, '?'),
               ('accumbens · vía directa', 'gb.accumbens.I.dMSN', None, '+'),
               ('hipotálamo ventromedial', 'hpt.vmh.I.glu', None, '+'),
               ('sustancia gris periacueductal', 'mes.pag.I.glu', None, '?'),
               ('orexina', 'hpt.lh.I.ORX', None, '+'),
               ('prefrontal ventromedial · capas 2/3', 'ctx.vmpfc.I.L23_IT', None, '+'),
               ('tálamo mediodorsal', 'tal.md.I.TC', None, '+'),
           ])
    # ------------------------------------------------------------------ vigilia y sueño (efectos químicos, lentos)
    on, off = inyecta('hpt.lh.*.ORX', 5.0)
    prueba('Vigilia: neuronas de orexina',
           'La orexina se libera por volumen sobre los núcleos de la vigilia (efecto lento, por receptores OX): '
           'locus coeruleus, rafe, tuberomamilar, ATV y prosencéfalo basal.',
           on, off, [
               ('locus coeruleus (noradrenalina)', 'pon.lc.*.NA', None, '+'),
               ('rafe dorsal (serotonina)', 'mes.rafe_dorsal.M.5HT', None, '+'),
               ('tuberomamilar (histamina)', 'hpt.tmn.*.HIS', None, '+'),
               ('ATV (dopamina)', 'gb.vta.*.DA', None, '+'),
               ('núcleo basal de Meynert (acetilcolina)', 'prb.ch4.*.ACh', None, '+'),
               ('corteza · piramidales', 'ctx.*.L23_IT ctx.*.L5_IT', None, '+'),
           ], quimica=[('orexina (nivel medio)', 'ORX', None, '+'),
                       ('noradrenalina en la corteza (nivel)', 'NA', 'dlpfc', '+'),
                       ('acetilcolina en la corteza (nivel)', 'ACh', 'dlpfc', '+')], lento=True)
    on, off = inyecta('hpt.vlpo.*.GABA', 5.0)
    prueba('Sueño: área preóptica ventrolateral',
           'El VLPO inhibe (GABA) a todos los núcleos de la vigilia: es el otro lado del interruptor sueño-vigilia.',
           on, off, [
               ('tuberomamilar (histamina)', 'hpt.tmn.*.HIS', None, '-'),
               ('locus coeruleus (noradrenalina)', 'pon.lc.*.NA', None, '-'),
               ('rafe dorsal (serotonina)', 'mes.rafe_dorsal.M.5HT', None, '-'),
               ('orexina', 'hpt.lh.*.ORX', None, '-'),
               ('corteza · piramidales', 'ctx.*.L23_IT ctx.*.L5_IT', None, '-'),
               ('tálamo · relevo', 'tal.*.TC', None, '?'),
           ], quimica=[('histamina (nivel medio)', 'HIS', None, '-'),
                       ('noradrenalina en la corteza (nivel)', 'NA', 'dlpfc', '-')], lento=True)
    return T


def main():
    escala = argumentos(0.05)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    t0 = time.time()
    c = preparar(escala)
    c.congelar(estructura=True, aprendizaje=True, homeostasis=True)
    c.reposo()
    c.avanzar(1000)
    L = [f'# Comunicación entre secciones del cerebro · escala {escala:g}', '',
         f'Red de {c.red.N:,} neuronas'.replace(',', '.') + f', {n} ensayos por prueba. Cada prueba: línea base → '
         'estímulo → reposo. «Predicho» es lo que se deduce de la anatomía documentada (↑ sube, ↓ baja, = control); '
         '✔ = se cumple con |t| ≥ 2,5; ≈ = dirección correcta sin llegar a la significación; ✘ = no se cumple.', '']
    cuerpo, resumen, datos = [], [], OrderedDict()
    tot = dict(si=0, debil=0, no=0)
    ctl = dict(si=0, no=0)
    for p in bateria(c):
        lect = OrderedDict((k, (pat, g)) for k, pat, g, _ in p['lecturas'])   # g: grupo o tramo (a, b)
        quim = OrderedDict((k, (s, r)) for k, s, r, _ in p['quimica'])
        esp = {k: e for k, _, _, e in p['lecturas']}
        esp.update({k: e for k, _, _, e in p['quimica']})
        if p['lento']:
            res = ensayos(c, p['on'], p['off'], lect, n=max(2, n - 2), ms_off=1500, ms_inicio=1500, ms_on=1500,
                          ms_fin=4000, quimica=quim)
        else:
            res = ensayos(c, p['on'], p['off'], lect, n=n, ms_off=600, ms_inicio=100, ms_on=500, ms_fin=300,
                          quimica=quim)
        cuerpo.append(tabla(p['titulo'], res, p['nota'], esp, unidad='Hz o nivel'))
        s = dict(si=0, debil=0, no=0)
        sc = dict(si=0, no=0)
        for k, (b, r, t) in res.items():
            v = veredicto(esp[k], b, r, t)
            if esp[k] == '0':
                sc[v] += 1
            elif v:
                s[v] += 1
        for k in s:
            tot[k] += s[k]
        for k in sc:
            ctl[k] += sc[k]
        resumen.append(f"| {p['titulo']} | {s['si']} | {s['debil']} | {s['no']} | "
                       f"{sc['si']} de {sc['si'] + sc['no']} |")
        datos[p['titulo']] = {k: dict(base=b, estimulo=r, t=t, predicho=esp[k], veredicto=veredicto(esp[k], b, r, t))
                              for k, (b, r, t) in res.items()}
        print(f"{p['titulo']}: {s['si']} ✔ {s['debil']} ≈ {s['no']} ✘ | controles {sc['si']}/{sc['si'] + sc['no']}"
              f" | {time.time() - t0:.0f} s", flush=True)
    n_pred = tot['si'] + tot['debil'] + tot['no']
    L += ['## Resumen', '',
          f"- Predicciones de cambio (↑ o ↓): **{tot['si']} de {n_pred} se cumplen** con significación, "
          f"{tot['debil']} van en la dirección correcta sin alcanzarla y {tot['no']} no se cumplen.",
          f"- Controles (poblaciones que no deberían cambiar): **{ctl['si']} de {ctl['si'] + ctl['no']}** se mantienen.",
          '', '| Prueba | ✔ | ≈ | ✘ | Controles estables |', '|---|---:|---:|---:|---:|'] + resumen + ['']
    L += ['## Pruebas', ''] + cuerpo
    suf = f'{escala:g}'
    ruta = escribir(f'estimulos_{suf}.md', '\n'.join(L))
    guardar_json(f'estimulos_{suf}.json', dict(escala=escala, ensayos=n, resumen=tot, controles=ctl, pruebas=datos))
    print(f'Informe: {ruta} | {tot} | controles {ctl} | {time.time() - t0:.0f} s reales')


if __name__ == '__main__':
    main()
