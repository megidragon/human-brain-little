# Sueño: regulación, fases, funciones y desarrollo

> Última revisión: 2026-12-11.

Amplía la sección 7 de [03-sistemas-funcionales.md](03-sistemas-funcionales.md#7-sueño-y-vigilia). Reúne lo necesario para modelar el sueño:

- qué lo pone en marcha y qué lo para;
- qué pasa en cada fase;
- para qué sirve;
- qué hace el cuerpo mientras se duerme;
- cómo es en el recién nacido.

## 1. Regulación: dos procesos y dos interruptores

- **Proceso S (homeostático).** La presión de sueño sube con la vigilia y baja durmiendo: es el modelo de dos procesos de Borbély (1982).
  - Su mediador mejor estudiado es la **adenosina**, que sale de la degradación del ATP que gasta la actividad neural y glial.
  - En el prosencéfalo basal del gato, la adenosina sube durante la vigilia, más aún si se prolonga, y baja durante el sueño de ondas lentas (Porkka-Heiskanen et al., 1997).
  - Frena a los sistemas activadores (receptores A1) y favorece al núcleo preóptico ventrolateral (receptores A2A) (revisado en Saper et al., 2010):
    - por A1 inhibe al prosencéfalo basal colinérgico (Arrigoni et al., 2006), al tuberomamilar (Oishi et al., 2008), a las neuronas de orexina (Liu y Gao, 2007), al locus coeruleus (Regenold e Illes, 1990) y a los colinérgicos del tegmento mesopontino (Rainnie et al., 1994);
    - por A2A excita a una parte de las neuronas del VLPO (Gallopin et al., 2005).
  - En el adulto, la presión sube despierto con una constante de tiempo de unas 18 h y baja dormido con una de unas 4 h (Daan, Beersma y Borbély, 1984).
- **Proceso C (circadiano).** El núcleo supraquiasmático marca a qué horas es más fácil dormir y a cuáles despertar. Lo sincroniza con la luz el tracto retinohipotalámico. Llega al interruptor a través de relevos del hipotálamo: la zona subparaventricular y el hipotálamo dorsomedial.
- **Interruptor sueño-vigilia (flip-flop)** (Saper et al., 2010).
  - Dos lados que se inhiben mutuamente: el núcleo preóptico ventrolateral (VLPO, con GABA y galanina) y los sistemas activadores (locus coeruleus, rafe, tuberomamilar, pedunculopontino y laterodorsal, y prosencéfalo basal).
  - El lado que gana apaga al otro, y por eso los cambios de estado son rápidos y completos.
  - La orexina del hipotálamo lateral estabiliza la vigilia. Sin ella el interruptor se vuelve inestable: es la narcolepsia.
  - Al adormecerse no callan todos a la vez. El tuberomamilar (histamina) deja de disparar ya en la somnolencia, antes de que empiece el sueño (Takahashi et al., 2006). El locus coeruleus dispara menos en el sueño de ondas lentas que despierto y casi nada en el REM, y sus cambios se adelantan a los del estado (Aston-Jones y Bloom, 1981).
- **Interruptor del REM** (Lu et al., 2006).
  - Dentro del sueño, otro par de grupos que se inhiben mutuamente, en el tegmento mesopontino, decide entre NREM y REM.
  - El grupo REM-on es el núcleo **sublaterodorsal**. El grupo REM-off son la **sustancia gris periacueductal ventrolateral** y el **tegmento pontino lateral**.
  - Las neuronas monoaminérgicas (locus coeruleus, rafe) callan en REM. Las colinérgicas del pedunculopontino y del laterodorsal disparan en vigilia y en REM.

## 2. Las fases

| | Vigilia | NREM (sueño de ondas lentas) | REM |
|---|---|---|---|
| Noradrenalina, serotonina, histamina | altas | bajas | casi nulas |
| Acetilcolina | alta | baja | alta |
| Tálamo | modo tónico: transmite | modo de ráfagas: husos con el núcleo reticular | tónico |
| Corteza | activada, desincronizada | oscilación lenta (< 1 Hz): fases *up* activas y *down* silenciosas; complejos K | activada |
| Hipocampo | theta | ondas agudas con rizos rápidos (*sharp-wave ripples*) | theta |
| Músculos | tono y movimiento voluntario | tono reducido | atonía, con sacudidas breves |

- **Del modo tónico al de ráfagas.** En vigilia, la acetilcolina, la noradrenalina, la serotonina y la histamina despolarizan las neuronas talamocorticales. Al retirarse, el tálamo pasa al modo de ráfagas, y con el núcleo reticular genera los husos (Steriade, McCormick y Sejnowski, 1993).
- **La acetilcolina en el NREM** cae mucho en la corteza y el hipocampo (Hasselmo, 2006).

## 3. Funciones

1. **Reactivación.** Las células de lugar del hipocampo que se activaron juntas durante la conducta vuelven a activarse juntas en el sueño de ondas lentas que sigue (Wilson y McNaughton, 1994). Lo hacen en secuencias comprimidas en el tiempo durante las ondas agudas con rizos, el patrón de población más síncrono del cerebro de los mamíferos (Buzsáki, 2015).
2. **Consolidación sistémica.** Lo aprendido pasa poco a poco del hipocampo a la neocorteza, y lo sostiene el acoplamiento de tres ritmos: las ondas lentas corticales, los husos talámicos y los rizos del hipocampo (Diekelmann y Born, 2010). La acetilcolina baja del NREM lo favorece (Hasselmo, 2006):
   - en vigilia, la acetilcolina suprime las conexiones recurrentes de CA3 y la retroalimentación cortical, y deja dominar a las entradas, lo que sirve para codificar;
   - al bajar, dominan la recurrencia y la retroalimentación, lo que sirve para consolidar;
   - subir la acetilcolina durante la consolidación debería entorpecerla.
3. **Homeostasis sináptica.** La hipótesis de la homeostasis sináptica sostiene que la vigilia potencia sinapsis y el sueño las renormaliza a la baja. Así mejora la relación señal-ruido y se recupera la capacidad de aprender (Tononi y Cirelli, 2014). En la corteza visual de la rata:
   - la homeostasis de la tasa de disparo **hacia arriba** ocurre en vigilia y se suprime durante el sueño (Hengen et al., 2016);
   - la homeostasis **hacia abajo** ocurre durante el sueño (Torrado Pacheco et al., 2021).
4. **REM.** El sueño rico en REM favorece la memoria no declarativa, y el rico en ondas lentas, la declarativa (Diekelmann y Born, 2010). Que el REM integre recuerdos nuevos con conocimientos antiguos, o que quite carga emocional a lo vivido, son hipótesis con menos apoyo.

## 4. El cuerpo durante el sueño

- **El tono muscular baja con las monoaminas.** La excitabilidad de las motoneuronas depende mucho de la serotonina y la noradrenalina que llegan del tronco del encéfalo. Generan corrientes persistentes de entrada que amplifican las respuestas de la motoneurona; sin ellas, la excitabilidad es muy baja (Heckman et al., 2009). Al dormir bajan las dos, y con ellas el tono.
- **En REM la atonía es activa.** Hace falta inhibir las motoneuronas a la vez por receptores ionotrópicos (GABA_A y glicina) y metabotrópicos (GABA_B): bloquear solo una de las dos clases no basta para impedirla (Brooks y Peever, 2012). Cuando falla aparece el trastorno de conducta del sueño REM.

## 5. El recién nacido

- **Cuánto duerme.** Unos dos tercios del día, repartidos en episodios de día y de noche. El sueño activo ocupa la mitad o más (Roffwarg, Muzio y Dement, 1966).
- **Dos estados de sueño:**
  - el **sueño activo**, precursor del REM: ojos cerrados con movimientos rápidos, respiración irregular, y atonía con **sacudidas** breves de las extremidades y la cara;
  - el **sueño tranquilo**, precursor del NREM: quieto y con la respiración regular.
- **Cómo empieza y cómo se distingue de la vigilia.** Hasta los 2-3 meses, los episodios de sueño suelen empezar en sueño activo, y los ojos bien abiertos son el signo más fiable de vigilia (Grigg-Damberger, 2016).
- **Las sacudidas no son ruido.** Salen del tronco del encéfalo durante la atonía, y lo que el cuerpo siente con ellas activa la corteza y el hipocampo inmaduros. Se propone que así se organizan los circuitos sensoriomotores (Blumberg, Marques e Iida, 2013).
- **Lo que todavía no está:**
  - los husos suelen estar presentes a los 2-3 meses;
  - las fases N1, N2 y N3 se distinguen hacia los 4-4,5 meses, y a veces ya a los 2-3 (Grigg-Damberger et al., 2007);
  - el ritmo día-noche del sueño y de las hormonas se establece después de los 2 meses, antes si hay ciclos de luz (Rivkees, 2003).

## Referencias

- Arrigoni E., Chamberlin N.L., Saper C.B., McCarley R.W. (2006). Adenosine inhibits basal forebrain cholinergic and noncholinergic neurons in vitro. *Neuroscience* 140(2):403–413.
- Aston-Jones G., Bloom F.E. (1981). Activity of norepinephrine-containing locus coeruleus neurons in behaving rats anticipates fluctuations in the sleep-waking cycle. *Journal of Neuroscience* 1(8):876–886.
- Blumberg M.S., Marques H.G., Iida F. (2013). Twitching in sensorimotor development from sleeping rats to robots. *Current Biology* 23(12):R532–R537. https://doi.org/10.1016/j.cub.2013.04.075
- Borbély A.A. (1982). A two process model of sleep regulation. *Human Neurobiology* 1(3):195–204.
- Brooks P.L., Peever J.H. (2012). Identification of the transmitter and receptor mechanisms responsible for REM sleep paralysis. *Journal of Neuroscience* 32(29):9785–9795. https://doi.org/10.1523/JNEUROSCI.0482-12.2012
- Buzsáki G. (2015). Hippocampal sharp wave-ripple: a cognitive biomarker for episodic memory and planning. *Hippocampus* 25(10):1073–1188. https://doi.org/10.1002/hipo.22488
- Daan S., Beersma D.G.M., Borbély A.A. (1984). Timing of human sleep: recovery process gated by a circadian pacemaker. *American Journal of Physiology* 246(2):R161–R183.
- Diekelmann S., Born J. (2010). The memory function of sleep. *Nature Reviews Neuroscience* 11(2):114–126. https://doi.org/10.1038/nrn2762
- Gallopin T., Luppi P.-H., Cauli B. et al. (2005). The endogenous somnogen adenosine excites a subset of sleep-promoting neurons via A2A receptors in the ventrolateral preoptic nucleus. *Neuroscience* 134(4):1377–1390.
- Grigg-Damberger M., Gozal D., Marcus C.L. et al. (2007). The visual scoring of sleep and arousal in infants and children. *Journal of Clinical Sleep Medicine* 3(2):201–240.
- Grigg-Damberger M.M. (2016). The visual scoring of sleep in infants 0 to 2 months of age. *Journal of Clinical Sleep Medicine* 12(3):429–445.
- Hasselmo M.E. (2006). The role of acetylcholine in learning and memory. *Current Opinion in Neurobiology* 16(6):710–715. https://doi.org/10.1016/j.conb.2006.09.002
- Heckman C.J. et al. (2009). Motoneuron excitability: the importance of neuromodulatory inputs. *Clinical Neurophysiology* 120(12):2040–2054. https://doi.org/10.1016/j.clinph.2009.08.009
- Hengen K.B., Torrado Pacheco A., McGregor J.N., Van Hooser S.D., Turrigiano G.G. (2016). Neuronal firing rate homeostasis is inhibited by sleep and promoted by wake. *Cell* 165(1):180–191. https://doi.org/10.1016/j.cell.2016.01.046
- Liu Z.-W., Gao X.-B. (2007). Adenosine inhibits activity of hypocretin/orexin neurons by the A1 receptor in the lateral hypothalamus: a possible sleep-promoting effect. *Journal of Neurophysiology* 97(1):837–848.
- Lu J., Sherman D., Devor M., Saper C.B. (2006). A putative flip–flop switch for control of REM sleep. *Nature* 441:589–594. https://doi.org/10.1038/nature04767
- Oishi Y., Huang Z.-L., Fredholm B.B., Urade Y., Hayaishi O. (2008). Adenosine in the tuberomammillary nucleus inhibits the histaminergic system via A1 receptors and promotes non-rapid eye movement sleep. *PNAS* 105(50):19992–19997.
- Porkka-Heiskanen T. et al. (1997). Adenosine: a mediator of the sleep-inducing effects of prolonged wakefulness. *Science* 276(5316):1265–1268. https://doi.org/10.1126/science.276.5316.1265
- Rainnie D.G., Grunze H.C.R., McCarley R.W., Greene R.W. (1994). Adenosine inhibition of mesopontine cholinergic neurons: implications for EEG arousal. *Science* 263(5147):689–692.
- Regenold J.T., Illes P. (1990). Inhibitory adenosine A1-receptors on rat locus coeruleus neurones. *Naunyn-Schmiedeberg's Archives of Pharmacology* 341(3):225–231.
- Rivkees S.A. (2003). Developing circadian rhythmicity in infants. *Pediatrics* 112(2):373–381. https://doi.org/10.1542/peds.112.2.373
- Roffwarg H.P., Muzio J.N., Dement W.C. (1966). Ontogenetic development of the human sleep-dream cycle. *Science* 152(3722):604–619. https://doi.org/10.1126/science.152.3722.604
- Saper C.B., Fuller P.M., Pedersen N.P., Lu J., Scammell T.E. (2010). Sleep state switching. *Neuron* 68(6):1023–1042. https://doi.org/10.1016/j.neuron.2010.11.032
- Steriade M., McCormick D.A., Sejnowski T.J. (1993). Thalamocortical oscillations in the sleeping and aroused brain. *Science* 262(5134):679–685. https://doi.org/10.1126/science.8235588
- Takahashi K., Lin J.-S., Sakai K. (2006). Neuronal activity of histaminergic tuberomammillary neurons during wake–sleep states in the mouse. *Journal of Neuroscience* 26(40):10292–10298.
- Tononi G., Cirelli C. (2014). Sleep and the price of plasticity: from synaptic and cellular homeostasis to memory consolidation and integration. *Neuron* 81(1):12–34. https://doi.org/10.1016/j.neuron.2013.12.025
- Torrado Pacheco A., Bottorff J., Gao Y., Turrigiano G.G. (2021). Sleep promotes downward firing rate homeostasis. *Neuron* 109(3):530–544. https://doi.org/10.1016/j.neuron.2020.11.001
- Wilson M.A., McNaughton B.L. (1994). Reactivation of hippocampal ensemble memories during sleep. *Science* 265(5172):676–679. https://doi.org/10.1126/science.8036517
