# 04 · Sinapsis, neurotransmisores y bases electrofisiológicas

> Cómo se comunican las neuronas: señal eléctrica dentro de la célula (potenciales de membrana y de acción) y señal química o eléctrica entre células (sinapsis). Incluye una tabla de los principales sistemas de neurotransmisión del cerebro humano.

---

## 1. Bases electrofisiológicas

### 1.1 Potencial de reposo
- La membrana neuronal en reposo está polarizada a unos **−60 a −70 mV** (interior negativo).
- Se debe a: (1) los **gradientes iónicos** mantenidos por la **bomba Na⁺/K⁺-ATPasa** (saca 3 Na⁺, mete 2 K⁺ por ATP); (2) la **permeabilidad en reposo dominada por K⁺** (canales de fuga K2P, Kir).
- **Ecuación de Nernst** (potencial de equilibrio de un ion): E = (RT/zF)·ln([ion]ₑₓₜ/[ion]ᵢₙₜ).
- **Ecuación de Goldman-Hodgkin-Katz**: el potencial de membrana es una media ponderada por las permeabilidades relativas de K⁺, Na⁺ y Cl⁻.

| Ion | [Intracelular] aprox. (mM) | [Extracelular] aprox. (mM) | Potencial de equilibrio aprox. |
|---|---|---|---|
| K⁺ | ~140 | ~5 | ≈ −90 mV |
| Na⁺ | ~10–15 | ~145 | ≈ +55 a +60 mV |
| Cl⁻ | ~5–10 (neurona madura) | ~110–120 | ≈ −65 a −75 mV |
| Ca²⁺ | ~0,0001 (100 nM) | ~1–2 | ≈ +120 mV o más |

(Valores típicos de mamífero, orden de magnitud de libro de texto.)

### 1.2 Potencial de acción
Descrito cuantitativamente por **Hodgkin y Huxley (1952)** en el axón gigante de calamar.

1. **Umbral** (~−55 mV): la despolarización abre canales de **Na⁺ dependientes de voltaje** (Nav) → entrada de Na⁺ → retroalimentación positiva (fase ascendente, pico ~+30/+40 mV).
2. **Inactivación de Nav** (en ~1 ms) + apertura retardada de canales de **K⁺ dependientes de voltaje** (Kv) → repolarización.
3. **Hiperpolarización posterior** (los Kv se cierran lentamente).
4. **Período refractario absoluto/relativo** → propagación unidireccional y frecuencia máxima limitada.

Propiedades: **todo o nada**, se inicia típicamente en el **segmento inicial del axón** (alta densidad de Nav1.6), se propaga sin decremento; en axones mielinizados por **conducción saltatoria** (velocidades desde <1 m/s en fibras amielínicas finas hasta ~100 m/s en las mielínicas gruesas).

### 1.3 Integración dendrítica
- Los **potenciales postsinápticos excitadores (PEPS)** e **inhibidores (PIPS)** se suman en el espacio y en el tiempo; las dendritas atenúan pasivamente la señal (teoría del cable: constante de longitud λ, constante de tiempo τ).
- Las dendritas no son pasivas: tienen canales activos que generan **espigas dendríticas** de Na⁺, de Ca²⁺ y de **NMDA**, y permiten **potenciales de acción retropropagados**. En neuronas humanas de capa 2/3 se describieron potenciales de acción dendríticos mediados por Ca²⁺ con propiedades inusuales (ver archivo 05: Gidon et al. 2020).

---

## 2. Estructura de la sinapsis

### 2.1 Sinapsis químicas

| Componente | Descripción |
|---|---|
| **Botón presináptico** | Contiene **vesículas sinápticas** (~40–50 nm) cargadas con neurotransmisor por transportadores vesiculares (VGLUT, VGAT, VMAT, VAChT) impulsados por la H⁺-ATPasa vesicular; mitocondrias |
| **Zona activa** | Región de la membrana presináptica donde se acoplan las vesículas; proteínas de andamiaje (RIM, Munc13, bassoon, piccolo) y **canales de Ca²⁺ dependientes de voltaje** (Cav2.1/2.2) |
| **Hendidura sináptica** | ~20 nm; moléculas de adhesión (neurexinas–neuroliginas, cadherinas) |
| **Densidad postsináptica (PSD)** | En sinapsis excitadoras: PSD-95, receptores AMPA/NMDA, Shank, Homer, CaMKII; en inhibidoras: gefirina, receptores GABA_A/glicina |
| **Espina dendrítica** | Protuberancia (~1 µm) donde se sitúan la mayoría de sinapsis glutamatérgicas corticales; compartimento bioquímico de Ca²⁺ |
| **Astrocito perisináptico** | Recaptación de transmisor, "sinapsis tripartita" (archivo 03) |

**Secuencia de transmisión**: potencial de acción → apertura de Cav → entrada de Ca²⁺ → sensor **sinaptotagmina** → fusión vesicular mediada por el complejo **SNARE** (sinaptobrevina/VAMP2, sintaxina-1, SNAP-25) → liberación cuántica → unión a receptores postsinápticos → terminación por **recaptación** (transportadores), **degradación enzimática** (p. ej. acetilcolinesterasa) o difusión → reciclaje de vesículas (endocitosis mediada por clatrina y otras vías).

**Tipos morfológicos (Gray)**: **tipo I / asimétricas** (PSD gruesa, típicamente excitadoras, sobre espinas) y **tipo II / simétricas** (típicamente inhibidoras, sobre somas, tallos dendríticos y segmentos iniciales).

**Dos familias de receptores**:
- **Ionotrópicos** (canales activados por ligando): respuesta rápida (ms). Ej.: AMPA, NMDA, kainato, GABA_A, glicina, nicotínicos, 5-HT₃, P2X.
- **Metabotrópicos** (acoplados a proteínas G): respuesta lenta y moduladora (de cientos de ms a minutos), segundos mensajeros. Ej.: mGluR, GABA_B, muscarínicos, dopaminérgicos, adrenérgicos, mayoría de serotoninérgicos, histaminérgicos, opioides, cannabinoides.

### 2.2 Sinapsis eléctricas
- Formadas por **uniones gap** (canales intercelulares de **conexinas**; en las neuronas de mamífero, principalmente **conexina 36 / Cx36**).
- Transmisión **bidireccional**, prácticamente **sin retraso**, permeable a iones y pequeñas moléculas.
- Funciones: **sincronización** de poblaciones (p. ej. redes de interneuronas PV y SST en corteza, oliva inferior, núcleo reticular del tálamo), oscilaciones.
- No son estáticas: neuromoduladores como la dopamina y la actividad glutamatérgica regulan su fuerza; durante el desarrollo interactúan con las sinapsis químicas en la formación de circuitos (Pereda 2014).

| | Química | Eléctrica |
|---|---|---|
| Hendidura | ~20 nm | ~3–4 nm (unión gap) |
| Retraso | ~0,5 a varios ms | ~0 |
| Dirección | Unidireccional (típica) | Bidireccional (puede rectificar) |
| Amplificación / signo | Puede amplificar; excitadora o inhibidora | No amplifica; siempre del mismo signo que la señal |
| Plasticidad | Muy rica (LTP/LTD) | Existe, más limitada |

---

## 3. Neurotransmisores y neuromoduladores

### 3.1 Tabla resumen

| Sistema | Síntesis (precursor → enzima clave) | Receptores principales | Núcleos de origen / células | Vías y funciones principales | Terminación |
|---|---|---|---|---|---|
| **Glutamato** | Glutamina → glutaminasa | Ionotrópicos: **AMPA**, **NMDA** (requiere glicina/D-serina y despolarización para retirar el Mg²⁺; permeable a Ca²⁺), **kainato**. Metabotrópicos: **mGluR1–8** (grupos I–III) | Piramidales corticales, células granulares, neuronas talámicas, etc. — **principal transmisor excitador** | Prácticamente todas las vías excitadoras largas y locales; plasticidad (LTP); excitotoxicidad | EAAT1/2 astrocitarios; ciclo glutamato–glutamina |
| **GABA** | Glutamato → **GAD65/67** | **GABA_A** (canal de Cl⁻; sitio de benzodiacepinas, barbitúricos, neuroesteroides, etanol); **GABA_B** (metabotrópico, abre GIRK) | Interneuronas corticales; MSN estriatales; Purkinje; globo pálido; sustancia negra reticulada; núcleo reticular talámico — **principal transmisor inhibidor** del encéfalo | Inhibición local, ritmo y sincronía; salidas de ganglios basales y cerebelo | GAT-1/3; GABA transaminasa |
| **Glicina** | Serina → serina hidroximetiltransferasa | **GlyR** (canal de Cl⁻; bloqueado por estricnina); coagonista obligatorio del NMDA | Interneuronas de **médula espinal** y **tronco encefálico** (p. ej. células de Renshaw) | Inhibición motora y sensorial espinal; reflejos | GlyT1/2 |
| **Dopamina (DA)** | Tirosina → **tirosina hidroxilasa** (limitante) → L-DOPA → DOPA descarboxilasa | **D1-like (D1, D5)**: Gs ↑AMPc. **D2-like (D2, D3, D4)**: Gi ↓AMPc | **Sustancia negra compacta** (A9), **área tegmental ventral** (A10), hipotálamo (A12, núcleo arcuato) | **Nigroestriatal** (movimiento; degenera en Parkinson); **mesolímbica** (recompensa, error de predicción); **mesocortical** (función ejecutiva, memoria de trabajo); **tuberoinfundibular** (inhibe prolactina) | DAT; MAO, COMT |
| **Noradrenalina (NA)** | Dopamina → **dopamina β-hidroxilasa** | **α1** (Gq), **α2** (Gi; autorreceptor), **β1–3** (Gs) | **Locus coeruleus** (protuberancia) — proyección difusa a todo el SNC; grupos A1–A7 del tronco | Alerta, vigilia, atención, respuesta al estrés, ganancia de la señal cortical, memoria emocional | NET; MAO, COMT |
| **Adrenalina** | NA → PNMT | α, β | Pequeños grupos del bulbo (C1–C3) | Control autonómico/cardiovascular | — |
| **Serotonina (5-HT)** | Triptófano → **triptófano hidroxilasa 2** (cerebral) → 5-HTP → descarboxilasa | **14 subtipos** en 7 familias: 5-HT₁ (Gi; p. ej. 1A autorreceptor), 5-HT₂ (Gq; 2A diana de psicodélicos), **5-HT₃ (ionotrópico)**, 5-HT₄,₆,₇ (Gs), 5-HT₅ | **Núcleos del rafe** (dorsal y medial, B1–B9) | Proyección difusa: estado de ánimo, sueño, apetito, impulsividad, dolor; diana de ISRS | SERT; MAO-A |
| **Acetilcolina (ACh)** | Colina + acetil-CoA → **colina acetiltransferasa (ChAT)** | **Nicotínicos** (ionotrópicos; p. ej. α4β2, α7) y **muscarínicos** M1–M5 (M1/3/5 Gq; M2/4 Gi) | **Prosencéfalo basal** (núcleo basal de Meynert, septum medial, banda diagonal) → corteza e hipocampo; **núcleos pedunculopontino y laterodorsal tegmental** → tálamo; **interneuronas colinérgicas estriatales**; motoneuronas (unión neuromuscular) | Atención, codificación de memoria, plasticidad cortical, sueño REM; degeneración del núcleo basal en Alzheimer (base de los inhibidores de colinesterasa) | **Acetilcolinesterasa** (degradación en la hendidura) |
| **Histamina** | Histidina → histidina descarboxilasa | **H1** (Gq), **H2** (Gs), **H3** (Gi; autorreceptor), H4 | **Núcleo tuberomamilar** del hipotálamo posterior | Vigilia (los antihistamínicos H1 que cruzan la BHE producen somnolencia), atención | HNMT (sin recaptación de alta afinidad conocida) |
| **Neuropéptidos** | Síntesis ribosomal de precursores grandes → procesamiento por prohormona convertasas; empaquetados en **vesículas de núcleo denso**; liberación con estimulación de alta frecuencia | Casi todos metabotrópicos (GPCR) | Muy diversos: opioides (encefalinas, β-endorfina, dinorfinas → receptores μ, δ, κ), **sustancia P** (NK1), **orexinas/hipocretinas** (hipotálamo lateral; vigilia — su pérdida causa narcolepsia tipo 1), **oxitocina** y **vasopresina** (núcleos paraventricular y supraóptico), **NPY**, **CRH**, somatostatina, VIP, CCK… | Dolor, estrés, apetito, conducta social, ritmos; con frecuencia **co-liberados** con un transmisor clásico | Peptidasas extracelulares (no recaptación) |
| **Endocannabinoides** | Lípidos sintetizados **a demanda** desde la membrana postsináptica: **anandamida (AEA)** y **2-araquidonilglicerol (2-AG**, vía DAGLα) | **CB1** (muy abundante en terminales presinápticos del SNC; diana del THC), **CB2** (sobre todo inmune/microglía) | Cualquier neurona postsináptica con suficiente Ca²⁺ / activación de Gq | **Señalización retrógrada**: suprimen la liberación presináptica (DSI/DSE: supresión de la inhibición/excitación inducida por despolarización); LTD | FAAH (AEA), MAGL (2-AG) |
| **Purinas (ATP, adenosina)** | ATP vesicular; adenosina por degradación extracelular | **P2X** (ionotrópicos), **P2Y**, **A1/A2A** (adenosina) | Neuronas y glía | Presión de sueño (adenosina; la cafeína es antagonista A1/A2A), modulación sináptica, señalización glial | Ectonucleotidasas, transportadores de nucleósidos |
| **Gases (NO)** | L-arginina → **óxido nítrico sintasa** (nNOS, activada por Ca²⁺/calmodulina) | Guanilato ciclasa soluble (↑GMPc) — no hay receptor de membrana | Neuronas nNOS⁺ (p. ej. algunas interneuronas) | Mensajero retrógrado/volumétrico, plasticidad, vasodilatación | Difusión, vida media corta |

### 3.2 Transmisores "clásicos" vs neuromoduladores
- **Transmisión rápida punto a punto** (ms): glutamato, GABA, glicina, ACh nicotínica.
- **Neuromodulación** (cientos de ms a minutos; con frecuencia **transmisión de volumen** desde varicosidades axónicas): dopamina, noradrenalina, serotonina, ACh muscarínica, histamina, neuropéptidos. Estos sistemas surgen de **núcleos pequeños** del tronco encefálico, hipotálamo y prosencéfalo basal (de unos miles a decenas/centenares de miles de neuronas) que proyectan de forma muy divergente a amplias regiones; cambian el **estado** global del cerebro (vigilia, atención, motivación).

### 3.3 Principio de Dale y co-transmisión
El "principio de Dale" (una neurona libera el mismo conjunto de transmisores en todas sus terminales) se mantiene en general, pero la **co-liberación** es común: GABA + neuropéptido (SST, VIP, NPY) en interneuronas; glutamato + dopamina en algunas neuronas del ATV; ACh + GABA en ciertas poblaciones.

---

## 4. Resumen
- El potencial de acción es un evento **todo-o-nada** generado por canales Nav y Kv (Hodgkin-Huxley), iniciado en el segmento inicial del axón.
- La mayoría de las sinapsis cerebrales son **químicas**; las **eléctricas** (Cx36) sincronizan redes, sobre todo de interneuronas.
- **Glutamato** (excitación) y **GABA** (inhibición) dominan la transmisión rápida; **monoaminas, ACh, histamina, neuropéptidos y endocannabinoides** modulan el estado de los circuitos desde núcleos pequeños con proyecciones difusas.

---

## Referencias

1. Purves D, Augustine GJ, Fitzpatrick D, et al. (eds.) (2001). *Neuroscience*, 2.ª ed. Sinauer Associates. Cap. 6 "Neurotransmitters" (NCBI Bookshelf NBK10795: https://www.ncbi.nlm.nih.gov/books/NBK10795/) y Cap. 7 "Neurotransmitter Receptors and Their Effects" (NBK11099: https://www.ncbi.nlm.nih.gov/books/NBK11099/).
2. Hodgkin AL, Huxley AF (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *Journal of Physiology* 117(4):500–544. DOI: 10.1113/jphysiol.1952.sp004764.
3. Pereda AE (2014). Electrical synapses and their functional interactions with chemical synapses. *Nature Reviews Neuroscience* 15(4):250–263. DOI: 10.1038/nrn3708. https://pmc.ncbi.nlm.nih.gov/articles/PMC4091911/
4. Tremblay R, Lee S, Rudy B (2016). GABAergic interneurons in the neocortex: from cellular properties to circuits. *Neuron* 91(2):260–292. DOI: 10.1016/j.neuron.2016.06.033.
5. Gidon A, Zolnik TA, Fidzinski P, et al. (2020). Dendritic action potentials and computation in human layer 2/3 cortical neurons. *Science* 367(6473):83–87. DOI: 10.1126/science.aax6239.

> Nota: los valores de concentraciones iónicas y la farmacología de receptores de las tablas son valores estándar de libro de texto (ref. 1) y se presentan como órdenes de magnitud.
