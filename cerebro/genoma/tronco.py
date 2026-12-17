# -*- coding: utf-8 -*-
"""
Tronco encefálico: mesencéfalo, puente y bulbo.  Aquí viven los núcleos de
relevo sensorial, los generadores de la salida motora y autónoma y los núcleos
de origen de los sistemas neuromoduladores, y aquí se cablean las neuronas de
entrada y de salida con el resto del encéfalo (con sus cruces anatómicos).

Fuente: 01-anatomia/05-tronco-cerebelo.md (núcleos, pares craneales, formación
reticular, tabla de neuromoduladores), 04-funcional/03-sistemas-funcionales.md
(vías visual, auditiva, somatosensorial, gustativa, motora) y
01-anatomia/06-sustancia-blanca-tractos.md (tracto corticoespinal: 85-90 %
cruzado; fibras corticopontinas).

Reflejos y generadores de patrón.  La base de conocimiento los sitúa (formación
reticular pontina paramediana: centro de la mirada horizontal; columna lateral
de la formación reticular: deglución; dorsomedial: termogénesis; «tronco y
médula: reflejos y generadores centrales de patrón») pero no detalla sus
circuitos.  Los de este módulo siguen la neuroanatomía clásica y están
abreviados: las interneuronas del asta de la médula (reflejo flexor de retirada
con inhibición recíproca y extensión cruzada), las neuronas de ráfaga y omnipausa
de la mirada horizontal, el generador de la deglución y el premotor simpático
térmico del rafe bulbar son una o dos poblaciones cada uno, y sus pesos son
valores elegidos.  Son reflejos de recién nacido: existen y van en la dirección
correcta ante estímulos fuertes, pero son toscos (no hay integrador de la posición
del ojo ni seguimiento suave); afinarlos es cosa del aprendizaje.
"""
from .salidas import SEGMENTOS
from .subcortical import INTERRUPTOR

# Relevo sensorial innato.  Es una sinapsis «conductora»: debe pesar más que el
# ruido de fondo de la neurona de relevo, o la señal se atenúa en cada estación
# (con w = 0.12 el sonido y el tacto apenas llegaban a la corteza).
REL = dict(regla='fija', w=0.30)
W_RELE = 0.25                          # relevos intermedios del tronco
FIJ = dict(regla='fija', sigma=1.0)    # conexión innata sin topografía


def musculo(segmento, extensor):
    """Subintervalo de las motoneuronas medulares de un músculo."""
    i = SEGMENTOS.index(segmento) * 2 + (1 if extensor else 0)
    return (i / 20.0, (i + 1) / 20.0)


def poblaciones(G):
    # ---------------- mesencéfalo ----------------
    G.pob('mes.cs.{h}.superficial', 'GLU', 500, 'superior_colliculus', doc='colículo superior, capas superficiales (mapa retinotópico)')
    G.pob('mes.cs.{h}.profundo', 'GLU_R', 500, 'superior_colliculus', doc='colículo superior, capas profundas (mapa motor de sacadas y orientación)')
    G.pob('mes.ci.{h}.glu', 'GLU', 700, 'inferior_colliculus', doc='colículo inferior (relevo auditivo obligado)')
    G.pob('mes.pag.{h}.glu', 'GLU', 300, 'midbrain', mni=(-3, -30, -10), doc='sustancia gris periacueductal: defensa y analgesia')
    G.pob('mes.pag.{h}.GABA', 'GABA_VTA', 100, 'midbrain', mni=(-3, -30, -10), doc='interneuronas GABA de la gris periacueductal (sensibles a opioides)')
    G.pob('mes.rojo.{h}.magno', 'GLU_R', 80, 'red_nucleus', doc='núcleo rojo magnocelular (tracto rubroespinal)')
    G.pob('mes.rojo.{h}.parvo', 'GLU', 220, 'red_nucleus', doc='núcleo rojo parvocelular (vía rubro-olivar)')
    G.pob('mes.ppn.{h}.ACh', 'ACH_TR', 160, 'ppn', **INTERRUPTOR, doc='pedunculopontino / laterodorsal (Ch5-Ch6): acetilcolina al tálamo')
    G.pob('mes.ppn.{h}.glu', 'GLU', 120, 'ppn', doc='pedunculopontino: neuronas glutamatérgicas')
    G.pob('mes.frm.{h}.glu', 'GLU_R', 400, 'midbrain', doc='formación reticular mesencefálica (sistema activador ascendente, mirada vertical)')
    G.pob('mes.pretecto.{h}.glu', 'GLU', 120, 'midbrain', mni=(-5, -30, -4), doc='área pretectal (reflejo fotomotor)')
    G.pob('mes.rafe_dorsal.M.5HT', 'SER', 240, 'raphe', **INTERRUPTOR, doc='rafe dorsal (B6-B7): serotonina al prosencéfalo')
    G.pob('mes.rafe_mediano.M.5HT', 'SER', 120, 'raphe', **INTERRUPTOR, mni=(0, -32, -24), doc='rafe mediano (B8): serotonina al hipocampo y septum')
    # ---------------- puente ----------------
    G.pob('pon.np.{h}.motor', 'GLU', 1500, 'pons', doc='núcleos pontinos, zona sensoriomotora (corteza -> cerebelo contralateral)')
    G.pob('pon.np.{h}.asoc', 'GLU', 1900, 'pons', doc='núcleos pontinos, zona asociativa (prefrontal y parietal)')
    G.pob('pon.np.{h}.visaud', 'GLU', 700, 'pons', doc='núcleos pontinos, zona visual-auditiva')
    G.pob('pon.lc.{h}.NA', 'NA', 100, 'locus_coeruleus', **INTERRUPTOR, doc='locus coeruleus (A6): noradrenalina difusa')
    G.pob('pon.pb.{h}.glu', 'GLU', 250, 'pons', mni=(-8, -34, -28), doc='núcleo parabraquial: relevo visceral, gustativo, del dolor y térmico')
    G.pob('pon.frp.{h}.glu', 'GLU_R', 400, 'pons', doc='formación reticular pontina (sobresalto, tono extensor, micción)')
    G.pob('pon.frpp.{h}.exc', 'GLU_R', 120, 'pons', tasa=2.0,
          doc='formación reticular pontina paramediana: neuronas excitadoras de ráfaga (mirada horizontal hacia ese lado)')
    G.pob('pon.frpp.{h}.inh', 'GABA', 60, 'pons', tasa=3.0,
          doc='formación reticular pontina paramediana: neuronas inhibidoras de ráfaga (frenan a los antagonistas y al centro del otro lado)')
    G.pob('pon.omnipausa.M.GABA', 'GABA_T', 60, 'pons', mni=(0, -32, -34),
          doc='neuronas omnipausa (rafe interpósito): frenan tónicamente a las de ráfaga y callan durante la sacada')
    G.pob('pon.trigemino.{h}.principal', 'GLU', 300, 'pons', mni=(-14, -34, -32), doc='núcleo sensitivo principal del trigémino')
    G.pob('pon.coclear.{h}.glu', 'GLU', 400, 'pons', mni=(-18, -38, -40), doc='núcleos cocleares')
    G.pob('pon.oliva_sup.{h}.glu', 'GLU', 200, 'pons', mni=(-10, -34, -38), doc='complejo olivar superior (localización del sonido)')
    G.pob('pon.vestibular.{h}.glu', 'GLU', 400, 'pons', mni=(-12, -40, -42), doc='núcleos vestibulares')
    # ---------------- bulbo ----------------
    G.pob('bul.nts.{h}.gustativo', 'GLU', 150, 'medulla', doc='núcleo del tracto solitario, porción gustativa')
    G.pob('bul.nts.{h}.visceral', 'GLU', 250, 'medulla', doc='núcleo del tracto solitario, porción visceral')
    G.pob('bul.gracil.{h}.glu', 'GLU', 200, 'medulla', doc='núcleo grácil (tacto de la mitad inferior del cuerpo)')
    G.pob('bul.cuneiforme.{h}.glu', 'GLU', 250, 'medulla', doc='núcleo cuneiforme (tacto de la mitad superior del cuerpo)')
    G.pob('bul.trigemino.{h}.espinal', 'GLU', 250, 'medulla', doc='núcleo espinal del trigémino (dolor y temperatura de la cara)')
    G.pob('bul.oliva.{h}.IO', 'IO', 500, 'inferior_olive', doc='oliva inferior: fibras trepadoras al cerebelo contralateral')
    G.pob('bul.lrn.{h}.glu', 'GLU', 250, 'medulla', doc='núcleo reticular lateral (fibras musgosas)')
    G.pob('bul.frb.{h}.glu', 'GLU_R', 400, 'medulla', doc='formación reticular bulbar (gigantocelular): tono, patrones orofaciales')
    G.pob('bul.rvlm.{h}.glu', 'GLU_T', 80, 'medulla', doc='bulbo rostral ventrolateral (premotor simpático)')
    G.pob('bul.cvlm.{h}.GABA', 'GABA', 60, 'medulla', doc='bulbo caudal ventrolateral (rama inhibidora del barorreflejo)')
    G.pob('bul.prebotzinger.{h}.ritmo', 'RITMO', 80, 'medulla', doc='complejo pre-Bötzinger (ritmo respiratorio)')
    G.pob('bul.rafe_magno.M.5HT', 'SER', 160, 'raphe', **INTERRUPTOR, mni=(0, -35, -50), doc='rafe magno / caudal (B1-B3): serotonina descendente')
    G.pob('bul.rafe_palido.{h}.glu', 'GLU_T', 80, 'raphe', mni=(-1, -36, -52), tasa=5.0,
          homeostasis=0.0,      # sin homeostasis adulta, como el resto del termostato (TERMOSTATO en subcortical.py)
          doc='rafe pálido / bulbo rostral medial: premotor simpático de la termogénesis y la vasoconstricción cutánea')
    G.pob('bul.deglucion.{h}.glu', 'GLU_R', 100, 'medulla', tasa=1.0,
          doc='generador del patrón de la deglución (columna lateral de la formación reticular, junto al tracto solitario)')
    G.pob('bul.deglucion.{h}.inh', 'GABA', 40, 'medulla', tasa=3.0,
          doc='interneuronas inhibidoras del generador de la deglución: terminan la ráfaga y detienen la respiración al tragar')
    # ---------------- médula espinal (interneuronas de los reflejos) ----------------
    G.pob('med.asta.{h}.flexora', 'GLU', 400, 'medula_espinal', tasa=2.0,
          doc='interneuronas excitadoras del asta de la médula: reflejo flexor de retirada (somatotopía pie -> mano)')
    G.pob('med.asta.{h}.inhibidora', 'GABA', 200, 'medula_espinal', tasa=3.0,
          doc='interneuronas inhibidoras del asta de la médula: inhibición recíproca de los extensores del miembro que se retira')


def conexiones(G):
    _vision(G)
    _audicion(G)
    _somestesia(G)
    _gusto_y_viscera(G)
    _vestibular(G)
    _motor(G)
    _reflejos(G)
    _defensa_y_activacion(G)
    _pontinos(G)


# ---------------------------------------------------------------------------
def _vision(G):
    for o in ((0.0, 0.5), (0.5, 1.0)):          # láminas ON y OFF
        G.con('ent.retina.{h}.nasal', 'tal.lgn.{c}.TC', 6, o=o, sigma=0.04, via='cn2: cruza en el quiasma óptico', **REL)
        G.con('ent.retina.{h}.temporal', 'tal.lgn.{h}.TC', 6, o=o, sigma=0.04, via='cn2: no cruza', **REL)
        G.con('ent.retina.{h}.nasal', 'mes.cs.{c}.superficial', 4, o=o, sigma=0.06, via='vía retinotectal', **REL)
        G.con('ent.retina.{h}.temporal', 'mes.cs.{h}.superficial', 2, o=o, sigma=0.06, via='vía retinotectal', **REL)
    for lado in ('{h}', '{c}'):
        G.con('ent.retina.{h}.iprgc', 'mes.pretecto.' + lado + '.glu', 5, w=0.12, via='cn2 -> pretecto', **FIJ)
        G.con('mes.pretecto.{h}.glu', 'sal.auto.' + lado + '.edinger_westphal', 8, w=0.10,
              via='reflejo fotomotor (directo y consensual)', **FIJ)
    G.con('ctx.v1.{h}.L5_ET', 'mes.cs.{h}.superficial', 4, sigma=0.1, via='corticotectal')
    G.con('ctx.visual_assoc.{h}.L5_ET', 'mes.pretecto.{h}.glu', 3, sigma=1.0, via='tríada de cerca')
    G.con('ctx.fef.{h}.L5_ET', 'mes.cs.{h}.profundo', 6, sigma=0.3, via='corticotectal')
    G.con('ctx.spl.{h}.L5_ET', 'mes.cs.{h}.profundo', 4, sigma=0.3, via='corticotectal')
    G.con('mes.cs.{h}.superficial', 'mes.cs.{h}.profundo', 14, sigma=0.08, regla='fija', w=0.25,
          via='local: del mapa visual al mapa motor, en registro')
    G.con('mes.cs.{h}.superficial', 'tal.pulvinar.{h}.TC', 5, sigma=0.2, regla='fija', w=0.10, via='tectopulvinar')
    G.con('mes.cs.{h}.superficial', 'tal.lp.{h}.TC', 3, sigma=0.2, regla='fija', w=0.10, via='tectotalámica')
    G.con('mes.cs.{h}.profundo', 'tal.il.{h}.TC', 3, w=0.08, **FIJ)
    G.con('mes.cs.{h}.profundo', 'mes.frm.{h}.glu', 4, w=0.08, **FIJ)
    G.con('mes.cs.{h}.profundo', 'mes.ppn.{h}.glu', 3, w=0.08, **FIJ)
    G.con('mes.cs.{h}.profundo', 'pon.np.{h}.visaud', 4, w=0.08, via='tectopontina', **FIJ)
    # generadores de la mirada
    # El colículo de un lado ve el hemicampo contrario y manda la mirada hacia él: excita a las neuronas de
    # ráfaga de la formación reticular pontina paramediana del otro lado, que contraen el recto lateral de su
    # lado y (por el fascículo longitudinal medial; las internucleares del abducens se abrevian) el recto
    # medial del ojo contrario.  Las inhibidoras de ráfaga callan a los antagonistas y al centro opuesto.
    G.con('mes.cs.{h}.profundo', 'pon.frp.{c}.glu', 6, w=0.10, via='tectorreticular (cruzada)', **FIJ)
    G.con('mes.cs.{h}.profundo', 'pon.frpp.{c}.exc', 12, w=0.20, via='tectorreticular (cruzada): sacadas', **FIJ)
    G.con('ctx.fef.{h}.L5_ET', 'pon.frpp.{c}.exc', 4, sigma=1.0, via='corticorreticular: sacadas voluntarias')
    G.con('pon.omnipausa.M.GABA', 'pon.frpp.{h}.exc', 8, w=0.25, via='compuerta de las sacadas', **FIJ)
    G.con('pon.frpp.{h}.inh', 'pon.omnipausa.M.GABA', 6, w=0.20, via='pausa durante la sacada', **FIJ)
    G.con('pon.frpp.{h}.exc', 'sal.ocular.{h}.VI', 14, w=0.20, via='mirada horizontal', **FIJ)
    G.con('pon.frpp.{h}.exc', 'sal.ocular.{c}.III', 12, d=(0.4, 0.6), w=0.20, via='fascículo longitudinal medial', **FIJ)
    G.con('pon.frpp.{h}.exc', 'pon.frpp.{h}.inh', 8, w=0.15, via='local', **FIJ)
    G.con('pon.frpp.{h}.inh', 'sal.ocular.{c}.VI', 10, w=0.20, via='inhibición del antagonista', **FIJ)
    G.con('pon.frpp.{h}.inh', 'sal.ocular.{h}.III', 8, d=(0.4, 0.6), w=0.20, via='inhibición del antagonista', **FIJ)
    G.con('pon.frpp.{h}.inh', 'pon.frpp.{c}.exc', 8, via='inhibición mutua de los dos centros de la mirada', **FIJ)
    G.con('mes.frm.{h}.glu', 'sal.ocular.{h}.III', 5, d=(0.0, 0.4), w=0.08, via='mirada vertical', **FIJ)
    G.con('mes.frm.{h}.glu', 'sal.ocular.{h}.III', 4, d=(0.6, 1.0), w=0.08, via='mirada vertical y párpado', **FIJ)
    G.con('mes.frm.{h}.glu', 'sal.ocular.{h}.IV', 5, w=0.08, via='mirada vertical', **FIJ)
    # tracto tectoespinal: orientación de la cabeza
    G.con('mes.cs.{h}.profundo', 'sal.medular.{c}.motoneuronas', 4, d=(0.5, 0.6), w=0.08, via='tectoespinal (cruzado)', **FIJ)
    G.con('mes.cs.{h}.profundo', 'sal.cuello.{c}.XI', 4, w=0.08, via='tectoespinal (cruzado)', **FIJ)


def _audicion(G):
    G.con('ent.coclea.{h}.ganglio_espiral', 'pon.coclear.{h}.glu', 8, sigma=0.03, via='cn8', **REL)
    G.con('pon.coclear.{h}.glu', 'pon.oliva_sup.{h}.glu', 6, sigma=0.08, regla='fija', w=W_RELE, via='cuerpo trapezoide')
    G.con('pon.coclear.{h}.glu', 'pon.oliva_sup.{c}.glu', 6, sigma=0.08, regla='fija', w=W_RELE, via='cuerpo trapezoide (cruza)')
    G.con('pon.coclear.{h}.glu', 'mes.ci.{c}.glu', 6, sigma=0.08, regla='fija', w=W_RELE, via='lemnisco lateral (cruza)')
    G.con('pon.oliva_sup.{h}.glu', 'mes.ci.{h}.glu', 6, sigma=0.08, regla='fija', w=W_RELE, via='lemnisco lateral')
    G.con('mes.ci.{h}.glu', 'mes.ci.{c}.glu', 2, sigma=0.1, regla='fija', w=0.06, via='comisura del colículo inferior')
    G.con('mes.ci.{h}.glu', 'tal.mgn.{h}.TC', 10, sigma=0.08, via='brazo del colículo inferior', **REL)
    G.con('mes.ci.{h}.glu', 'mes.cs.{h}.profundo', 3, sigma=0.3, regla='fija', w=0.08, via='mapa auditivo del espacio')
    G.con('pon.coclear.{h}.glu', 'pon.frp.{h}.glu', 4, w=0.08, via='reflejo de sobresalto', **FIJ)
    G.con('pon.coclear.{h}.glu', 'mes.frm.{h}.glu', 2, w=0.06, **FIJ)
    G.con('ctx.a1.{h}.L5_ET', 'mes.ci.{h}.glu', 3, sigma=0.15, via='corticocolicular')


def _somestesia(G):
    # ---- tacto y propiocepción: columna dorsal -> lemnisco medial
    G.con('ent.tacto.{h}.cuerpo', 'bul.gracil.{h}.glu', 8, o=(0.0, 0.5), sigma=0.05, via='fascículo grácil', **REL)
    G.con('ent.tacto.{h}.cuerpo', 'bul.cuneiforme.{h}.glu', 8, o=(0.5, 1.0), sigma=0.05, via='fascículo cuneiforme', **REL)
    G.con('ent.propio.{h}.cuerpo', 'bul.gracil.{h}.glu', 4, o=(0.0, 0.5), sigma=0.05, via='fascículo grácil', **REL)
    G.con('ent.propio.{h}.cuerpo', 'bul.cuneiforme.{h}.glu', 4, o=(0.5, 1.0), sigma=0.05, via='fascículo cuneiforme', **REL)
    G.con('bul.gracil.{h}.glu', 'tal.vpl.{c}.TC', 6, d=(0.0, 0.5), sigma=0.06, via='lemnisco medial (cruza en el bulbo)', **REL)
    G.con('bul.cuneiforme.{h}.glu', 'tal.vpl.{c}.TC', 6, d=(0.5, 1.0), sigma=0.06, via='lemnisco medial (cruza en el bulbo)', **REL)
    G.con('ent.tacto.{h}.cara', 'pon.trigemino.{h}.principal', 8, sigma=0.05, via='cn5', **REL)
    G.con('ent.propio.{h}.mandibula', 'pon.trigemino.{h}.principal', 3, via='cn5', w=0.10, **FIJ)
    G.con('ent.propio.{h}.mandibula', 'sal.masticacion.{h}.V', 4, d=(0.0, 0.5), w=0.08, via='reflejo mandibular (monosináptico)', **FIJ)
    G.con('pon.trigemino.{h}.principal', 'tal.vpm.{c}.TC', 8, sigma=0.06, via='lemnisco trigeminal (cruza)', **REL)
    G.con('pon.trigemino.{h}.principal', 'tal.vpm.{h}.TC', 2, sigma=0.06, via='trigeminotalámico dorsal (no cruza)', **REL)
    G.con('pon.trigemino.{h}.principal', 'mes.frm.{h}.glu', 2, w=0.06, **FIJ)
    # ---- dolor: sistema anterolateral (ya cruzado en la médula)
    G.con('ent.dolor.{h}.cuerpo', 'tal.vpl.{c}.TC', 3, sigma=0.08, via='tracto espinotalámico', **REL)
    G.con('ent.dolor.{h}.cuerpo', 'tal.il.{c}.TC', 4, w=0.12, via='tracto espinotalámico (medial)', **FIJ)
    G.con('ent.dolor.{h}.cuerpo', 'mes.pag.{c}.glu', 4, w=0.12, via='espinomesencefálico', **FIJ)
    G.con('ent.dolor.{h}.cuerpo', 'pon.pb.{c}.glu', 5, w=0.12, via='espinoparabraquial', **FIJ)
    G.con('ent.dolor.{h}.cuerpo', 'bul.frb.{c}.glu', 3, w=0.10, via='espinorreticular', **FIJ)
    G.con('ent.dolor.{h}.cuerpo', 'bul.frb.{h}.glu', 2, w=0.10, via='espinorreticular', **FIJ)
    G.con('ent.dolor.{h}.cuerpo', 'mes.frm.{c}.glu', 3, w=0.10, via='espinorreticular', **FIJ)
    G.con('ent.dolor.{h}.cara', 'bul.trigemino.{h}.espinal', 8, sigma=0.08, via='cn5 (tracto espinal)', **REL)
    G.con('bul.trigemino.{h}.espinal', 'tal.vpm.{c}.TC', 4, sigma=0.1, via='trigeminotalámico ventral (cruza)', **REL)
    G.con('bul.trigemino.{h}.espinal', 'tal.il.{c}.TC', 3, w=0.10, **FIJ)
    G.con('bul.trigemino.{h}.espinal', 'pon.pb.{h}.glu', 3, w=0.10, **FIJ)
    G.con('bul.trigemino.{h}.espinal', 'mes.pag.{c}.glu', 2, w=0.10, **FIJ)
    G.con('bul.trigemino.{h}.espinal', 'sal.auto.{h}.salivatorio', 3, d=(0.0, 1 / 3.0), w=0.08, via='lagrimeo reflejo', **FIJ)
    G.con('bul.trigemino.{h}.espinal', 'sal.facial.{h}.VII', 4, d=(0.0, 0.5), w=0.08, via='reflejo corneal', **FIJ)
    G.con('bul.trigemino.{h}.espinal', 'sal.facial.{c}.VII', 3, d=(0.0, 0.5), w=0.08, via='reflejo corneal (consensual)', **FIJ)
    # ---- temperatura cutánea
    # el parabraquial lateral, y no el tálamo, lleva la temperatura de la piel a la conducta (huir del
    # frío o del calor; Yahiro 2017).  El frío entra con más fuerza: la piel tiene muchas más fibras de
    # frío que de calor, y el frío de la piel por sí solo ya es un estrés (eje CRH, locus coeruleus).
    for t, k, w in (('calor', 4, 0.08), ('frio', 5, 0.12)):
        G.con('ent.' + t + '.{h}.piel', 'pon.pb.{c}.glu', k, w=w, via='espinoparabraquial', **FIJ)
        G.con('ent.' + t + '.{h}.piel', 'tal.vpmpc.{c}.TC', 3, w=0.10, via='tracto espinotalámico', **FIJ)
    G.con('ent.calor.{h}.piel', 'hpt.mpo.{c}.GABA', 3, w=0.10, via='parabraquio-preóptica (abreviada)', **FIJ)
    G.con('ent.frio.{h}.piel', 'hpt.dmh.{c}.glu', 3, w=0.10, via='parabraquio-hipotalámica (abreviada)', **FIJ)
    # ---- tacto afectivo (fibras C táctiles): no va al parabraquial genérico, que aquí es un relevo
    # aversivo (dolor, temperatura, víscera).  Las vías al hipotálamo y a la oxitocina están abreviadas:
    # en el ratón la caricia libera dopamina (Elias 2023), activa la oxitocina del paraventricular a
    # través de la sustancia gris periacueductal (Yu 2022; Tang 2020) y sacia la necesidad social
    # (Liu 2025); el acicalamiento sube la beta-endorfina en el mono (Keverne 1989) y la caricia de la
    # pareja cambia el sistema opioide mu en el ser humano (Nummenmaa 2016).  La vía a los opioides es,
    # por tanto, la más hipotética de las tres.  La de la dopamina va directa al área tegmental ventral:
    # en el animal pasa por la sustancia gris periacueductal y la oxitocina del paraventricular, que
    # excita a esas neuronas de dopamina (Yu 2022; Hung 2017).  Por el hipotálamo lateral, que también
    # excita a la habénula lateral, la caricia no movía la dopamina.
    G.con('ent.tacto_afectivo.{h}.piel', 'tal.vpmpc.{c}.TC', 3, w=0.10,
          via='tracto espinotalámico (lámina I -> VMpo -> ínsula posterior)', **FIJ)
    G.con('ent.tacto_afectivo.{h}.piel', 'gb.vta.{c}.DA', 4, w=0.10, via='caricia -> dopamina (abreviada)', **FIJ)
    G.con('ent.tacto_afectivo.{h}.piel', 'sal.endo.{c}.oxitocina', 4, w=0.12,
          via='caricia -> oxitocina del paraventricular (abreviada)', **FIJ)
    G.con('ent.tacto_afectivo.{h}.piel', 'hpt.arc.{c}.POMC', 3, w=0.08, via='caricia -> opioides endógenos (abreviada)', **FIJ)
    G.con('ent.tacto_afectivo.{h}.piel', 'hpt.mpo.{c}.compania', 4, w=0.10,
          via='el contacto sacia la necesidad social (abreviada)', **FIJ)
    # ---- arco reflejo miotático (segmentario)
    G.con('ent.propio.{h}.cuerpo', 'sal.medular.{h}.motoneuronas', 3, sigma=0.05, regla='fija', w=0.06,
          via='reflejo miotático (arco medular)')


def _gusto_y_viscera(G):
    hum = 'ent.humoral.M.sensores'
    dulce, amargo, umami = (0.0, 0.2), (0.6, 0.8), (0.8, 1.0)
    baro, quimio, gastrico, nausea = (0.0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0)
    toxinas, co2 = (6 / 8.0, 7 / 8.0), (7 / 8.0, 1.0)
    # ---- gusto
    G.con('ent.gusto.{h}.ganglios', 'bul.nts.{h}.gustativo', 8, sigma=0.03, via='tracto solitario', **REL)
    G.con('bul.nts.{h}.gustativo', 'tal.vpmpc.{h}.TC', 8, sigma=0.2, regla='fija', w=W_RELE, via='tracto tegmental central (ipsilateral)')
    G.con('bul.nts.{h}.gustativo', 'pon.pb.{h}.glu', 5, w=0.08, **FIJ)
    G.con('bul.nts.{h}.gustativo', 'sal.auto.{h}.salivatorio', 4, d=(1 / 3.0, 1.0), w=0.10, via='reflejo salival', **FIJ)
    G.con('bul.nts.{h}.gustativo', 'bul.frb.{h}.glu', 2, w=0.06, **FIJ)
    # valencia innata del sabor: dulce -> recompensa ; amargo -> aversión
    G.con('bul.nts.{h}.gustativo', 'hpt.lh.{h}.glu', 5, o=dulce, w=0.12, via='dulce -> recompensa (NTS-parabraquial-hipotálamo lateral, abreviada)', **FIJ)
    G.con('bul.nts.{h}.gustativo', 'mes.ppn.{h}.glu', 4, o=dulce, w=0.12, via='dulce -> recompensa (abreviada)', **FIJ)
    G.con('bul.nts.{h}.gustativo', 'hpt.lh.{h}.glu', 3, o=umami, w=0.10, via='umami -> recompensa (abreviada)', **FIJ)
    G.con('bul.nts.{h}.gustativo', 'epi.habenula.{h}.lateral', 8, o=amargo, w=0.25, via='amargo -> aversión (abreviada)', **FIJ)
    G.con('bul.nts.{h}.gustativo', 'amg.cel.{h}.GABA', 4, o=amargo, w=0.10, via='amargo -> aversión (abreviada)', **FIJ)
    # ---- víscera
    G.con('ent.visceral.{h}.vago', 'bul.nts.{h}.visceral', 8, sigma=0.03, via='tracto solitario', **REL)
    G.con('bul.nts.{h}.visceral', 'pon.pb.{h}.glu', 5, w=0.08, **FIJ)
    G.con('bul.nts.{h}.visceral', 'tal.vpmpc.{h}.TC', 3, sigma=0.3, regla='fija', w=0.08)
    G.con('bul.nts.{h}.visceral', 'bul.cvlm.{h}.GABA', 8, o=baro, w=0.10, via='barorreflejo', **FIJ)
    G.con('bul.nts.{h}.visceral', 'sal.auto.{h}.vago_cardiaco', 8, o=baro, w=0.10, via='barorreflejo', **FIJ)
    G.con('bul.cvlm.{h}.GABA', 'bul.rvlm.{h}.glu', 10, w=0.14, via='barorreflejo', **FIJ)
    G.con('bul.rvlm.{h}.glu', 'sal.auto.{h}.simpatico', 10, w=0.08, via='bulboespinal', **FIJ)
    G.con('bul.nts.{h}.visceral', 'bul.prebotzinger.{h}.ritmo', 4, o=quimio, w=0.08, via='quimiorreflejo', **FIJ)
    G.con('bul.nts.{h}.visceral', 'bul.rvlm.{h}.glu', 3, o=quimio, w=0.08, via='quimiorreflejo', **FIJ)
    G.con('bul.nts.{h}.visceral', 'sal.auto.{h}.vago_dorsal', 6, o=gastrico, w=0.10, via='reflejo vago-vagal', **FIJ)
    G.con('bul.nts.{h}.visceral', 'bul.frb.{h}.glu', 3, o=nausea, w=0.08, via='reflejo emético', **FIJ)
    G.con('bul.nts.{h}.visceral', 'pon.lc.{h}.NA', 2, w=0.06, **FIJ)
    G.con('bul.nts.{h}.visceral', 'mes.frm.{h}.glu', 2, w=0.06, **FIJ)
    G.con(hum, 'bul.nts.{h}.visceral', 4, o=toxinas, d=nausea, w=0.12, via='área postrema', **FIJ)
    G.con(hum, 'bul.prebotzinger.{h}.ritmo', 8, o=co2, w=0.08, via='quimiorreceptores centrales', **FIJ)
    G.con(hum, 'bul.rvlm.{h}.glu', 3, o=co2, w=0.08, **FIJ)
    G.con(hum, 'pon.lc.{h}.NA', 3, o=co2, w=0.08, **FIJ)
    G.con('ctx.insula_ant.{h}.L5_ET', 'bul.nts.{h}.visceral', 2, sigma=1.0, via='corticobulbar visceral')
    G.con('ctx.insula_ant.{h}.L5_ET', 'pon.pb.{h}.glu', 2, sigma=1.0, via='corticobulbar visceral')
    # ---- respiración
    G.con('bul.prebotzinger.{h}.ritmo', 'bul.prebotzinger.{c}.ritmo', 5, w=0.06, via='comisural', **FIJ)
    for lado in ('{h}', '{c}'):
        G.con('bul.prebotzinger.{h}.ritmo', 'sal.respiracion.' + lado + '.frenico', 10, w=0.08, via='bulboespinal respiratoria', **FIJ)
    G.con('bul.prebotzinger.{h}.ritmo', 'sal.lengua.{h}.XII', 3, d=(0.0, 0.5), w=0.06, **FIJ)
    G.con('bul.prebotzinger.{h}.ritmo', 'sal.faringe.{h}.ambiguo', 3, d=(0.5, 1.0), w=0.06, **FIJ)


def _vestibular(G):
    horizontal, verticales, otolitos = (0.0, 0.2), (0.2, 0.6), (0.6, 1.0)
    G.con('ent.vestibular.{h}.ganglio', 'pon.vestibular.{h}.glu', 8, sigma=0.05, via='cn8', **REL)
    # reflejo vestíbulo-ocular (arco de tres neuronas)
    # (con el mismo peso que la vía de la mirada de _vision, que llega a las mismas motoneuronas: más débil,
    # la mirada le quitaba casi todo el efecto)
    G.con('pon.vestibular.{h}.glu', 'sal.ocular.{c}.VI', 12, o=horizontal, w=0.20, via='reflejo vestíbulo-ocular', **FIJ)
    G.con('pon.vestibular.{h}.glu', 'sal.ocular.{h}.III', 10, o=horizontal, d=(0.4, 0.6), w=0.20, via='reflejo vestíbulo-ocular', **FIJ)
    G.con('pon.vestibular.{h}.glu', 'sal.ocular.{c}.III', 3, o=verticales, d=(0.0, 0.4), w=0.08, via='reflejo vestíbulo-ocular', **FIJ)
    G.con('pon.vestibular.{h}.glu', 'sal.ocular.{c}.IV', 3, o=verticales, w=0.08, via='reflejo vestíbulo-ocular', **FIJ)
    # vestibuloespinal lateral: tono extensor antigravitatorio del mismo lado
    for seg in SEGMENTOS:
        G.con('pon.vestibular.{h}.glu', 'sal.medular.{h}.motoneuronas', 4, o=otolitos, d=musculo(seg, True),
              w=0.06, via='vestibuloespinal lateral', **FIJ)
    for lado in ('{h}', '{c}'):
        G.con('pon.vestibular.{h}.glu', 'sal.cuello.' + lado + '.XI', 3, w=0.06, via='vestibuloespinal medial', **FIJ)
    G.con('pon.vestibular.{h}.glu', 'tal.vpl.{c}.TC', 2, w=0.08, via='vestíbulo-talámica', **FIJ)
    G.con('pon.vestibular.{h}.glu', 'bul.frb.{h}.glu', 2, w=0.06, **FIJ)
    G.con('pon.vestibular.{h}.glu', 'mes.frm.{h}.glu', 2, w=0.06, **FIJ)


def _motor(G):
    # ---- tracto corticoespinal: 88 % cruzado, 12 % directo
    for area, k in (('m1', 14), ('premotor', 4), ('sma', 4), ('s1', 2), ('spl', 1)):
        o = 'ctx.' + area + '.{h}.L5_ET'
        G.con(o, 'sal.medular.{c}.motoneuronas', k * 0.88, o=(0.0, 0.7), sigma=0.05, w=0.08,
              via='cst (cruzado en la decusación piramidal)')
        G.con(o, 'sal.medular.{h}.motoneuronas', k * 0.12, o=(0.0, 0.7), sigma=0.05, w=0.08,
              via='cst (directo, no cruzado)')
    # ---- fibras corticobulbares desde la zona de la cara de M1
    m1 = 'ctx.m1.{h}.L5_ET'
    zona = {'VII': (0.70, 0.82), 'V': (0.82, 0.88), 'XII': (0.88, 0.94), 'amb': (0.94, 1.0)}
    cb = dict(sigma=1.0, w=0.08)
    G.con(m1, 'sal.facial.{c}.VII', 10, o=zona['VII'], d=(0.5, 1.0), via='corticobulbar (cara inferior: solo contralateral)', **cb)
    G.con(m1, 'sal.facial.{c}.VII', 6, o=zona['VII'], d=(0.0, 0.5), via='corticobulbar (cara superior: bilateral)', **cb)
    G.con(m1, 'sal.facial.{h}.VII', 6, o=zona['VII'], d=(0.0, 0.5), via='corticobulbar (cara superior: bilateral)', **cb)
    for lado in ('{h}', '{c}'):
        G.con(m1, 'sal.masticacion.' + lado + '.V', 6, o=zona['V'], via='corticobulbar (bilateral)', **cb)
        G.con(m1, 'sal.faringe.' + lado + '.ambiguo', 6, o=zona['amb'], via='corticobulbar (bilateral)', **cb)
    G.con(m1, 'sal.lengua.{c}.XII', 8, o=zona['XII'], via='corticobulbar (predominio contralateral)', **cb)
    G.con(m1, 'sal.lengua.{h}.XII', 2, o=zona['XII'], via='corticobulbar', **cb)
    G.con(m1, 'sal.cuello.{h}.XI', 5, o=(0.35, 0.42), via='corticobulbar', **cb)
    G.con(m1, 'sal.cuello.{c}.XI', 3, o=(0.35, 0.42), via='corticobulbar', **cb)
    # ---- vía rubroespinal
    for area, k in (('m1', 4), ('premotor', 2)):
        G.con('ctx.' + area + '.{h}.L5_ET', 'mes.rojo.{h}.magno', k, sigma=0.3, via='corticorrubral')
    for area, k in (('m1', 2), ('premotor', 3), ('sma', 2), ('dlpfc', 1.5)):
        G.con('ctx.' + area + '.{h}.L5_ET', 'mes.rojo.{h}.parvo', k, sigma=0.3, via='corticorrubral')
    for seg in ('codo', 'muneca', 'dedos_mano'):
        G.con('mes.rojo.{h}.magno', 'sal.medular.{c}.motoneuronas', 4, d=musculo(seg, False), w=0.08,
              via='rubroespinal (cruzado)', **FIJ)
    # ---- vías reticuloespinales (musculatura axial y proximal, bilateral)
    for area, k in (('premotor', 3), ('sma', 2), ('m1', 2)):
        G.con('ctx.' + area + '.{h}.L5_ET', 'pon.frp.{h}.glu', k, sigma=1.0, via='corticorreticular')
        G.con('ctx.' + area + '.{h}.L5_ET', 'bul.frb.{h}.glu', k, sigma=1.0, via='corticorreticular')
    for seg in ('cadera', 'tronco', 'cuello', 'hombro'):
        G.con('pon.frp.{h}.glu', 'sal.medular.{h}.motoneuronas', 3, d=musculo(seg, True), w=0.06, via='reticuloespinal pontino', **FIJ)
        G.con('pon.frp.{h}.glu', 'sal.medular.{c}.motoneuronas', 2, d=musculo(seg, True), w=0.06, via='reticuloespinal pontino', **FIJ)
        G.con('bul.frb.{h}.glu', 'sal.medular.{h}.motoneuronas', 3, d=musculo(seg, False), w=0.06, via='reticuloespinal bulbar', **FIJ)
        G.con('bul.frb.{h}.glu', 'sal.medular.{c}.motoneuronas', 2, d=musculo(seg, False), w=0.06, via='reticuloespinal bulbar', **FIJ)
    # ---- generadores de patrones orofaciales y esfínteres
    G.con('bul.frb.{h}.glu', 'sal.lengua.{h}.XII', 3, w=0.06, via='patrones orofaciales', **FIJ)
    G.con('bul.frb.{h}.glu', 'sal.masticacion.{h}.V', 3, w=0.06, via='patrones orofaciales', **FIJ)
    G.con('bul.frb.{h}.glu', 'sal.facial.{h}.VII', 3, w=0.06, via='patrones orofaciales', **FIJ)
    G.con('bul.frb.{h}.glu', 'sal.faringe.{h}.ambiguo', 4, w=0.06, via='patrones orofaciales', **FIJ)
    G.con('pon.frp.{h}.glu', 'sal.facial.{h}.VII', 3, d=(0.0, 0.5), w=0.06, via='parpadeo / sobresalto', **FIJ)
    G.con('pon.frp.{h}.glu', 'sal.auto.{h}.sacro', 4, w=0.08, via='centro pontino de la micción', **FIJ)


def _reflejos(G):
    """Reflejos y generadores de patrón que no pasan por el prosencéfalo (ver la cabecera del módulo)."""
    # ---- reflejo flexor de retirada: nociceptor -> interneuronas del asta -> flexores de ese miembro,
    #      con inhibición recíproca de sus extensores y extensión cruzada de la pierna contraria.
    #      Las láminas del dolor y de las motoneuronas comparten somatotopía: pie y pierna ocupan (0, 0.4)
    #      y brazo y mano (0.6, 1).  El tronco no tiene retirada (por eso las zonas dejan un margen).
    #      La compuerta opioide, serotoninérgica y noradrenérgica de `ent.dolor.*` (genoma/quimica.py)
    #      actúa antes del arco, así que la analgesia también lo frena.
    G.con('ent.dolor.{h}.cuerpo', 'med.asta.{h}.flexora', 6, sigma=0.03, regla='fija', w=0.30,
          via='aferentes nociceptivos (arco medular)')
    G.con('med.asta.{h}.flexora', 'med.asta.{h}.inhibidora', 6, sigma=0.04, regla='fija', w=0.20, via='local')
    miembros = (((0.0, 0.36), ('tobillo', 'rodilla', 'cadera')), ((0.64, 1.0), ('hombro', 'codo', 'muneca')))
    for zona, segs in miembros:
        for seg in segs:
            G.con('med.asta.{h}.flexora', 'sal.medular.{h}.motoneuronas', 10, o=zona, d=musculo(seg, False), w=0.25,
                  via='reflejo flexor de retirada', **FIJ)
            G.con('med.asta.{h}.inhibidora', 'sal.medular.{h}.motoneuronas', 8, o=zona, d=musculo(seg, True), w=0.20,
                  via='inhibición recíproca', **FIJ)
    for seg in ('rodilla', 'cadera'):
        G.con('med.asta.{h}.flexora', 'sal.medular.{c}.motoneuronas', 6, o=(0.0, 0.36), d=musculo(seg, True), w=0.20,
              via='reflejo de extensión cruzada', **FIJ)
    # ---- deglución: los aferentes del glosofaríngeo y el vago terminan directamente sobre el generador
    #      (el grupo dorsal, en el núcleo del tracto solitario).  El genoma no tiene mecanorreceptores de la
    #      faringe: hacen de disparador las líneas gustativas de lo apetecible (dulce, salado y umami; el
    #      amargo y el ácido no), con el tacto de la boca (V3) de refuerzo.  El generador contrae la faringe
    #      de los dos lados, retrae la lengua, cierra la mandíbula y detiene un instante la respiración.
    for sabor in ((0.0, 0.4), (0.8, 1.0)):
        G.con('ent.gusto.{h}.ganglios', 'bul.deglucion.{h}.glu', 6, o=sabor, via='tracto solitario -> generador', sigma=1.0, **REL)
    G.con('pon.trigemino.{h}.principal', 'bul.deglucion.{h}.glu', 3, o=(2 / 3.0, 1.0), w=0.08, via='tacto intraoral', **FIJ)
    G.con('bul.deglucion.{h}.glu', 'bul.deglucion.{h}.glu', 10, w=0.50, via='local: excitación recurrente (ráfaga)', **FIJ)
    G.con('bul.deglucion.{h}.glu', 'bul.deglucion.{c}.glu', 6, w=0.30, via='comisural: los dos lados tragan a la vez', **FIJ)
    G.con('bul.deglucion.{h}.glu', 'bul.deglucion.{h}.inh', 8, w=0.15, via='local', **FIJ)
    G.con('bul.deglucion.{h}.inh', 'bul.deglucion.{h}.glu', 8, w=0.20, via='local: termina la ráfaga', **FIJ)
    G.con('bul.deglucion.{h}.inh', 'bul.prebotzinger.{h}.ritmo', 3, w=0.15, via='apnea de la deglución', **FIJ)
    for lado in ('{h}', '{c}'):
        G.con('bul.deglucion.{h}.glu', 'sal.faringe.' + lado + '.ambiguo', 12, d=(0.0, 0.5), w=0.25, via='deglución', **FIJ)
    G.con('bul.deglucion.{h}.glu', 'sal.lengua.{h}.XII', 6, d=(0.5, 1.0), w=0.15, via='deglución', **FIJ)
    G.con('bul.deglucion.{h}.glu', 'sal.masticacion.{h}.V', 3, d=(0.0, 0.5), w=0.08, via='deglución', **FIJ)
    # ---- premotor simpático térmico: el rafe pálido es tónico; lo frenan las neuronas sensibles al calor
    #      del preóptico y lo excita el dorsomedial (genoma/subcortical.py).  Sus grupos de destino en la
    #      columna intermediolateral: vasoconstricción (2/6, 3/6) y termogénesis (5/6, 1).
    G.con('bul.rafe_palido.{h}.glu', 'sal.auto.{h}.simpatico', 14, d=(5 / 6.0, 1.0), w=0.20, via='bulboespinal: termogénesis', **FIJ)
    G.con('bul.rafe_palido.{h}.glu', 'sal.auto.{h}.simpatico', 12, d=(2 / 6.0, 3 / 6.0), w=0.18,
          via='bulboespinal: vasoconstricción cutánea', **FIJ)


def _defensa_y_activacion(G):
    # ---- sustancia gris periacueductal
    G.con('mes.pag.{h}.GABA', 'mes.pag.{h}.glu', 10, w=0.12, via='local', **FIJ)
    G.con('mes.pag.{h}.glu', 'bul.rafe_magno.M.5HT', 6, w=0.08, via='modulación descendente del dolor', **FIJ)
    G.con('mes.pag.{h}.glu', 'bul.frb.{h}.glu', 5, w=0.08, via='conducta defensiva', **FIJ)
    G.con('mes.pag.{h}.glu', 'pon.frp.{h}.glu', 3, w=0.08, **FIJ)
    G.con('mes.pag.{h}.glu', 'bul.rvlm.{h}.glu', 3, w=0.08, **FIJ)
    G.con('mes.pag.{h}.glu', 'pon.lc.{h}.NA', 3, w=0.08, **FIJ)
    G.con('mes.pag.{h}.glu', 'tal.il.{h}.TC', 3, w=0.08, **FIJ)
    G.con('mes.pag.{h}.glu', 'sal.faringe.{h}.ambiguo', 4, d=(0.5, 1.0), w=0.08, via='vocalización', **FIJ)
    for area in ('vmpfc', 'acc'):
        a = 'ctx.' + area + '.{h}.L5_ET'
        G.con(a, 'mes.pag.{h}.glu', 2, sigma=1.0, via='corticotegmental')
        G.con(a, 'hpt.lh.{h}.glu', 2, sigma=1.0, via='haz prosencefálico medial')
        G.con(a, 'hpt.pvn.{h}.preauto', 2, sigma=1.0, via='haz prosencefálico medial')
    # ---- parabraquial (salidas no descritas en otros módulos)
    G.con('pon.pb.{h}.glu', 'tal.vpmpc.{h}.TC', 4, w=0.08, **FIJ)
    G.con('pon.pb.{h}.glu', 'tal.il.{h}.TC', 2, w=0.08, **FIJ)
    G.con('pon.pb.{h}.glu', 'hpt.mnpo.{h}.glu', 3, w=0.06, **FIJ)
    G.con('pon.pb.{h}.glu', 'pon.lc.{h}.NA', 3, w=0.08, **FIJ)
    # ---- sistema reticular activador ascendente
    G.con('mes.frm.{h}.glu', 'tal.il.{h}.TC', 6, w=0.08, via='sistema reticular activador', **FIJ)
    G.con('mes.frm.{h}.glu', 'tal.lm.{h}.TC', 3, w=0.08, via='sistema reticular activador', **FIJ)
    G.con('mes.frm.{h}.glu', 'hpt.lh.{h}.glu', 2, w=0.06, via='sistema reticular activador', **FIJ)
    G.con('mes.frm.{h}.glu', 'hpt.tmn.{h}.HIS', 2, w=0.06, via='sistema reticular activador', **FIJ)
    G.con('mes.frm.{h}.glu', 'pon.lc.{h}.NA', 2, w=0.06, **FIJ)
    G.con('mes.frm.{h}.glu', 'mes.ppn.{h}.glu', 3, w=0.06, **FIJ)
    G.con('mes.frm.{h}.glu', 'mes.ppn.{h}.ACh', 3, w=0.06, **FIJ)
    # ---- aferencias de los núcleos moduladores
    G.con('bul.frb.{h}.glu', 'pon.lc.{h}.NA', 5, w=0.08, via='paragigantocelular -> locus coeruleus', **FIJ)
    G.con('bul.frb.{h}.glu', 'bul.rafe_magno.M.5HT', 2, w=0.06, **FIJ)
    for area in ('vmpfc', 'acc', 'ofc'):
        G.con('ctx.' + area + '.{h}.L5_ET', 'pon.lc.{h}.NA', 1.5, sigma=1.0, via='corticotegmental')
    for area in ('vmpfc', 'ofc'):
        G.con('ctx.' + area + '.{h}.L5_ET', 'mes.rafe_dorsal.M.5HT', 2, sigma=1.0, via='corticotegmental')
    G.con('hpt.lh.{h}.glu', 'mes.rafe_dorsal.M.5HT', 2, w=0.06, **FIJ)
    G.con('hpt.lh.{h}.glu', 'mes.ppn.{h}.ACh', 2, w=0.06, **FIJ)
    for area in ('m1', 'premotor'):
        G.con('ctx.' + area + '.{h}.L5_ET', 'mes.ppn.{h}.glu', 2, sigma=1.0, via='corticotegmental')
    G.con('mes.ppn.{h}.glu', 'tal.il.{h}.TC', 4, w=0.08, **FIJ)
    G.con('mes.ppn.{h}.glu', 'pon.frp.{h}.glu', 3, w=0.06, via='región locomotora mesencefálica', **FIJ)
    G.con('mes.ppn.{h}.glu', 'bul.frb.{h}.glu', 3, w=0.06, via='región locomotora mesencefálica', **FIJ)
    G.con('mes.ppn.{h}.glu', 'gb.stn.{h}.glu', 2, w=0.06, **FIJ)


def _pontinos(G):
    """Fibras corticopontinas: toda la neocorteza informa al cerebelo."""
    ponto = {
        'motor': [('m1', 3), ('premotor', 2.5), ('sma', 1.5), ('s1', 2), ('spl', 1.5), ('operculum', 0.5)],
        'asoc': [('dlpfc', 2.5), ('dmpfc', 1), ('vlpfc', 1), ('frontopolar', 1), ('fef', 0.7),
                 ('broca', 0.8), ('angular', 1.2), ('smg', 1.2), ('precuneus', 1), ('pcc', 0.8),
                 ('acc', 0.8), ('mtg', 0.8), ('wernicke', 0.5), ('ofc', 0.4), ('vmpfc', 0.4)],
        'visaud': [('v5mt', 1.5), ('visual_assoc', 2), ('v2v3', 1.5), ('v1', 0.7), ('stg', 1.5),
                   ('a1', 0.5), ('spl', 1)],
    }
    for zona, lista in ponto.items():
        for area, k in lista:
            G.con('ctx.' + area + '.{h}.L5_ET', 'pon.np.{h}.' + zona, k, sigma=0.3,
                  via='corticopontina (internal_capsule)')
