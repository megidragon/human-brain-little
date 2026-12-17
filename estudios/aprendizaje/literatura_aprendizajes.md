# Qué partes del cerebro cambian con cada tipo de aprendizaje

Resumen de la literatura (búsqueda del 15 de diciembre de 2026) que sirve de referencia a la batería de aprendizaje
general (`p42_general.py`).  Las poblaciones son las del modelo (`docs/POBLACIONES.md`).

| Aprendizaje | Regiones que cambian (poblaciones del modelo) | Señal de enseñanza y regla | Paradigma sencillo | Referencias |
|---|---|---|---|---|
| Habilidad motora y secuencias | Fase rápida: `gb.caudate`, `cbl.ant/VI/VIII` con `cbl.dentado/interpuesto`, `ctx.premotor`, `ctx.dlpfc`. Fase lenta: `gb.putamen`, `ctx.m1` (LTP en L2/3), `ctx.sma`, `tal.vl/va` | Hebb/LTP en la corteza; tres factores con dopamina (`gb.snc`) en el estriado; error de la fibra trepadora en el cerebelo | Tiempo de reacción serial | Dayan y Cohen 2011, Neuron, https://pubmed.ncbi.nlm.nih.gov/22078504/ ; Rioult-Pedotti et al. 2000, Science, https://doi.org/10.1126/science.290.5491.533 |
| Adaptación motora y parpadeo | `cbl.VI.purkinje` (LTD paralela–Purkinje), `cbl.interpuesto.glu` (LTP de las musgosas), `bul.oliva.IO`, `pon.np.visaud` (vía del EC), `pon.trigemino`/`bul.trigemino` (EI), `mes.rojo.magno` (salida), `cbl.*.NO` (cierra el bucle) | Fibra trepadora = error: paralela + trepadora da LTD, paralela sola LTP; la inhibición núcleo-olivar apaga el error al aprender | Tono que termina con un soplo en la córnea; alcance con campo de fuerzas | Freeman y Steinmetz 2011, Learn Mem, https://pmc.ncbi.nlm.nih.gov/articles/PMC3861981 ; Shadmehr y Mussa-Ivaldi 1994, J Neurosci, https://pmc.ncbi.nlm.nih.gov/articles/PMC6577492 |
| Condicionamiento clásico aversivo y apetitivo | Miedo: `amg.bla.pir` (LTP de `tal.mgn`/`ctx.a1`), `amg.cel` → `amg.cem` → `mes.pag`; extinción `ctx.vmpfc` → `amg.itc`; contexto `hip.*`. Apetitivo: `gb.vta.DA` → `gb.accumbens`; `epi.habenula.lateral` → `mes.rmtg` → ATV | Miedo: Hebb (EC débil + despolarización por el EI) modulado por noradrenalina (`pon.lc`). Apetitivo: error de predicción dopaminérgico; la habénula da el error negativo | Tono + estímulo nocivo; tono + comida | Johansen et al. 2011, Cell, https://pmc.ncbi.nlm.nih.gov/articles/PMC3215943/ ; Schultz et al. 1997, Science, https://pubmed.ncbi.nlm.nih.gov/9054347/ ; Matsumoto y Hikosaka 2007, Nature, https://www.nature.com/articles/nature05860 |
| Operante y hábitos | Dirigido a metas: `gb.caudate` + `ctx.dlpfc/acc/ofc`. Hábito: `gb.putamen` + `ctx.m1/premotor`. Salida `gb.gpi/snr/gpe/stn` → `tal.va/md` | Dopamina fásica como tercer factor en la sinapsis corticoestriatal (LTP D1, LTD D2) | Acción → recompensa; devaluación; inversión | Yin y Knowlton 2006, Nat Rev Neurosci, https://www.nature.com/articles/nrn1919 ; Reynolds et al. 2001, Nature, https://doi.org/10.1038/35092560 |
| Declarativa, episódica y espacial | `ctx.entorhinal` → `hip.dg` → `hip.ca3` → `hip.ca1` → `hip.sub`; `ctx.parahippocampal`, `ctx.retrosplenial`, `hpt.mamilar`, `tal.an`; lento: neocorteza | LTP dependiente de NMDA en un ensayo; theta y acetilcolina del septum y novedad (DA/NA) la habilitan | Meta oculta por claves lejanas; objeto-lugar | Morris et al. 1982, Nature, https://doi.org/10.1038/297681a0 ; Whitlock et al. 2006, Science, https://pubmed.ncbi.nlm.nih.gov/16931756/ |
| Memoria de trabajo y reglas | `ctx.dlpfc`, `ctx.vlpfc`, `ctx.fef`, `ctx.spl/smg`, `tal.md`, `gb.caudate`, `ctx.frontopolar` | Mantenimiento por actividad persistente (no exige cambio sináptico); la regla se aprende por error de recompensa en bucles prefrontal–estriado | Emparejamiento diferido con la muestra | Wallis et al. 2001, Nature, https://pubmed.ncbi.nlm.nih.gov/11418860 ; Bolkan et al. 2017, Nat Neurosci, https://www.nature.com/articles/nn.4568 |
| Perceptivo visual, auditivo y táctil | `ctx.a1`, `ctx.v1`, `ctx.v4`, `ctx.s1`, `ctx.stg`; habilitador `prb.ch4.ACh` | Hebb/STDP habilitada por acetilcolina del núcleo basal emparejada con el estímulo | Discriminación de tonos; orientación de rejillas; vibración | Recanzone et al. 1993, J Neurosci, https://pmc.ncbi.nlm.nih.gov/articles/PMC6576321 ; Schoups et al. 2001, Nature, https://www.doi.org/10.1038/35087601 |
| Música | `ctx.a1/stg`, `ctx.premotor`, `ctx.sma`, `gb.putamen` (pulso), `cbl.*` (temporización), `ctx.m1` | Acoplamiento auditivo-motor: error entre lo previsto y lo oído + refuerzo dopaminérgico | Sincronizar golpes con un metrónomo; secuencia tecla → nota | Zatorre et al. 2007, Nat Rev Neurosci, https://pubmed.ncbi.nlm.nih.gov/17585307/ ; Bengtsson et al. 2005, Nat Neurosci, https://pubmed.ncbi.nlm.nih.gov/16116456/ |
| Lenguaje y aprendizaje estadístico | `ctx.stg`, `ctx.wernicke`, `ctx.broca`, `ctx.premotor`, `ctx.smg`, estriado | No supervisado: probabilidades de transición (Hebb/predicción) | Flujo de sílabas con «palabras» definidas por sus transiciones | Saffran et al. 1996, Science, https://pubmed.ncbi.nlm.nih.gov/8943209/ ; López-Barroso et al. 2013, PNAS, https://pmc.ncbi.nlm.nih.gov/articles/PMC3740909 |
| Habituación, sensibilización y aversión al sabor | `pon.coclear` → `pon.frp` → médula; `med.asta.flexora`; `mes.cs`, `mes.ci`. Sabor: `bul.nts` → `pon.pb` → `tal.vpmpc` → `ctx.insula_ant`/`ctx.operculum`, `amg.bla`, `amg.cel` | Depresión homosináptica en la propia vía; sensibilización heterosináptica. Sabor: malestar visceral como EI, con demora larga | Tono fuerte repetido; sabor nuevo seguido de malestar | Rankin et al. 2009, Neurobiol Learn Mem, https://pmc.ncbi.nlm.nih.gov/articles/PMC2754195 ; Carter et al. 2015, J Neurosci, https://pmc.ncbi.nlm.nih.gov/articles/PMC4363386 |
| Social/imitación y olfativo | `ctx.broca`, `ctx.premotor`, `ctx.smg`; `olf.bulbo`, `olf.piriforme`, `amg.come`, `amg.bla`, `ctx.ofc` | Asociación sensoriomotora hebbiana; LTP asociativa en piriforme | Observar y repetir un movimiento; olor + contacto o alimento | Rizzolatti y Craighero 2004, Annu Rev Neurosci, https://doi.org/10.1146/annurev.neuro.27.070203.144230 ; Wilson y Sullivan 2011, Neuron, https://pubmed.ncbi.nlm.nih.gov/22099455/ |
| Sueño y homeostasis | `hip.ca3/ca1` (ondas agudas), `tal.trn` y relevos (husos), neocorteza (ondas lentas), `hpt.vlpo`, `hpt.lh`, `hpt.tmn`, `pon.lc`, `mes.ppn`, `prb.ch4` | Reactivación hipocampal acoplada a onda lenta y huso → transferencia a la corteza; reescalado a la baja | Aprender → dormir o velar → volver a medir | Diekelmann y Born 2010, Nat Rev Neurosci, https://doi.org/10.1038/nrn2762 ; Tononi y Cirelli 2014, Neuron, https://pmc.ncbi.nlm.nih.gov/articles/3921176/ |

## Regiones que esos paradigmas no ejercitan, y con qué se cubrirían

- `cbl.X`, `pon.vestibular`: adaptación del reflejo vestíbulo-ocular (Boyden, Katoh y Raymond 2004, Annu Rev Neurosci).
- `cbl.verm_post`, `cbl.fastigio`, `mes.cs.profundo`, `pon.frpp`, `ctx.fef`: adaptación sacádica.
- `cbl.verm_ant`, `bul.lrn`: adaptación postural o de la marcha.
- `cbl.crusI/crusII/VIIB/IX`, `pon.np.asoc`: temporización de intervalos o memoria de trabajo con carga.
- `med.premotora`, `med.ia`: condicionamiento operante del reflejo H (Wolpaw y Tennissen 2001, Annu Rev Neurosci).
- `hpt.arc`, `hpt.lh.glu`, `hpt.vmh`, `hpt.pvn`, `hpt.mnpo`, `hpt.dmh`: incentivo según el estado (hambre, sed).
- `hpt.scn`: arrastre del reloj por la luz.  `hpt.mpo`, `prb.septum.lateral`: preferencia por compañía.
- `prb.bnst`: amenaza sostenida.  `epi.habenula.medial`, `mes.ipn`, `cla.claustro`: sin paradigma clásico claro.
- `tal.pulvinar`, `tal.lp`, `tal.il`, `tal.lm`: atención espacial con clave; alternancia diferida.
- `ctx.v5mt`: dirección del movimiento.  `ctx.fusiform/itg/temporal_pole`: pares asociados visuales.
- Relevos y generadores innatos (`bul.rvlm/cvlm/prebotzinger/deglucion`, `bul.gracil/cuneiforme`, `pon.oliva_sup`,
  `mes.pretecto`): se ejercitan como entrada o salida; no se espera plasticidad propia.

## Reservas

- En la memoria de trabajo la evidencia es de actividad, no de plasticidad medida.
- La señal de enseñanza del aprendizaje estadístico y de la imitación no tiene consenso.
- Caudado ≈ estriado dorsomedial y putamen ≈ dorsolateral es la homología habitual entre roedor y primate.
- Citas dadas de memoria por el buscador y no comprobadas: Thompson y Spencer 1966 (habituación), Garcia y Koelling
  1966 (aversión al sabor), Kilgard y Merzenich 1998 (núcleo basal y mapa auditivo), Hopp y Fuchs 2004 (sacadas).
