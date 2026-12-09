# 01 · Organización general del encéfalo humano

> Nivel: neuroanatomía macroscópica. Las cifras numéricas llevan su fuente entre corchetes [n] (ver "Referencias"). Cuando una cifra es de manual o aproximada se indica.

---

## 1. Divisiones del sistema nervioso central (SNC)

El SNC comprende **encéfalo** y **médula espinal**. La nomenclatura clásica del encéfalo deriva de las vesículas embrionarias del tubo neural (estadio de 3 vesículas → estadio de 5 vesículas):

| Vesícula primaria | Vesícula secundaria | Derivados adultos | Cavidad ventricular |
|---|---|---|---|
| **Prosencéfalo** (cerebro anterior) | **Telencéfalo** | Corteza cerebral, sustancia blanca hemisférica, ganglios basales (estriado, pálido), amígdala, hipocampo, bulbo olfatorio, prosencéfalo basal | Ventrículos laterales |
| | **Diencéfalo** | Tálamo, hipotálamo, epitálamo (epífisis, habénula), subtálamo, retina y nervio óptico, neurohipófisis | Tercer ventrículo |
| **Mesencéfalo** (cerebro medio) | Mesencéfalo | Tectum (colículos), tegmento, pedúnculos cerebrales, sustancia negra | Acueducto cerebral (de Silvio) |
| **Rombencéfalo** (cerebro posterior) | **Metencéfalo** | Protuberancia (puente) y cerebelo | Cuarto ventrículo (porción superior) |
| | **Mielencéfalo** | Bulbo raquídeo (médula oblonga) | Cuarto ventrículo (porción inferior) |

```mermaid
graph TD
  SNC[SNC] --> E[Encéfalo]
  SNC --> ME[Médula espinal]
  E --> P[Prosencéfalo]
  E --> M[Mesencéfalo]
  E --> R[Rombencéfalo]
  P --> T[Telencéfalo: corteza, ganglios basales, hipocampo, amígdala]
  P --> D[Diencéfalo: tálamo, hipotálamo, epitálamo, subtálamo]
  R --> Met[Metencéfalo: protuberancia + cerebelo]
  R --> Mie[Mielencéfalo: bulbo]
  M --> TB[Tronco del encéfalo]
  Met --> TB
  Mie --> TB
```

**Tronco del encéfalo** (uso clínico): mesencéfalo + protuberancia + bulbo. El cerebelo se considera aparte aunque derive del metencéfalo. "Cerebro" en sentido estricto = telencéfalo + diencéfalo.

Ejes de referencia: por la flexura cefálica, en el prosencéfalo el eje rostro-caudal es horizontal (anterior–posterior), mientras que en tronco y médula es casi vertical. "Dorsal" en la corteza equivale a superior; en el tronco equivale a posterior (Purves et al., *Neuroscience*; Kandel et al., *Principles of Neural Science*) [12, 13].

---

## 2. Cifras clave

| Magnitud | Valor | Comentario / fuente |
|---|---|---|
| Peso del encéfalo adulto | ~1.2–1.4 kg | Serie de >8.000 autopsias: media 1.336 g (varones) y 1.198 g (mujeres) [1]. Dekaban & Sadowsky (1978): el encéfalo masculino pesa de media ~9,8 % más que el femenino; el peso declina desde los 45–50 años, ~11 % entre el pico (~19 años) y los ≥86 años [2]. |
| % del peso corporal | ~2 % | Cifra estándar repetida por Raichle (atribuida a Clarke & Sokoloff 1999) [3]. |
| Consumo energético | ~20 % del metabolismo basal corporal | Raichle & Gusnard 2002; Raichle 2010 [3, 4]. Mantener potenciales de reposo supone <15 % del gasto cerebral; la mayor parte va a potenciales de acción y a restaurar flujos iónicos postsinápticos [4]. |
| Neuronas totales | 86,1 ± 8,1 × 10⁹ | Fraccionador isotrópico, varones adultos [5]. |
| Células no neuronales | 84,6 ± 9,8 × 10⁹ | Relación glía:neurona ≈ 1:1 en el conjunto (no 10:1 como se decía) [5]. |
| Neuronas del cerebelo | ~69 × 10⁹ (~80 % del total) | En ~10 % de la masa encefálica [5]. |
| Neuronas de la corteza cerebral | ~16 × 10⁹ | [5]. |
| Superficie de la neocorteza | ~973 cm² por hemisferio (≈1.950 cm² total) | Superficie de "midthickness", dos cohortes [6]. Aprox. 2/3 de la superficie cortical queda oculta dentro de surcos [14]. |
| Superficie del córtex cerebeloso | ~1.590 cm² (≈78 % de la neocorteza) | Reconstrucción a nivel de folias, un espécimen post mortem [7]. |
| Espesor cortical | ~2,5 mm de media (rango ~1–4,5 mm) | Medición automática por RM (base de FreeSurfer) [8]. Más grueso en corteza motora/temporal anterior, más delgado en V1 y S1 (área 3b). |
| Volumen de LCR | ~150 mL (≈25 mL ventricular, ≈125 mL subaracnoideo) | [9]. |
| Producción de LCR | ~0,3–0,6 mL/min (≈430–860 mL/día; la cifra clásica es ~500 mL/día) | Varía según el método de medida; el LCR se renueva ~4 veces al día y el recambio se enlentece con la edad [9, 10]. |

**Sustancia gris vs. blanca.** En el adulto joven, sustancia gris y blanca tienen volúmenes del mismo orden de magnitud (la gris algo mayor). La fracción de gris disminuye de forma casi lineal desde la juventud, mientras que la blanca sigue una trayectoria en U invertida con pico en la mediana edad, por lo que el cociente GM/WM cambia con la edad [11]. Los valores exactos dependen del método de segmentación; no hay una única cifra canónica.

---

## 3. Meninges

| Capa | Características | Espacios asociados |
|---|---|---|
| **Duramadre** (paquimeninge) | Fibrosa, dos hojas craneales (perióstica y meníngea). Forma pliegues: **hoz del cerebro**, **tienda del cerebelo** (separa compartimentos supra/infratentorial), hoz del cerebelo, diafragma de la silla turca. Entre ambas hojas discurren los **senos venosos durales** (sagital superior e inferior, recto, transversos, sigmoideos, cavernosos). Inervación sensitiva principal: trigémino (V) y ramas cervicales altas/vago en fosa posterior. | Espacio epidural (virtual en cráneo; real en conducto raquídeo); espacio subdural (virtual; hematoma subdural por rotura de venas puente). |
| **Aracnoides** | Avascular; trabéculas hacia la piamadre. Las **granulaciones aracnoideas** (vellosidades) protruyen en los senos durales y son una vía clásica de reabsorción del LCR. | **Espacio subaracnoideo** con LCR, arterias del polígono de Willis; dilataciones = **cisternas** (magna/cerebelobulbar, pontina, interpeduncular, quiasmática, ambiens/perimesencefálica, de la lámina terminal). |
| **Piamadre** | Íntimamente adherida a la superficie; acompaña a los vasos al entrar al parénquima (delimita espacios perivasculares/de Virchow-Robin). Forma la tela coroidea de los plexos. | Espacio perivascular (vía glinfática, §5). |

**Linfáticos meníngeos.** Louveau et al. (2015) describieron vasos linfáticos funcionales a lo largo de los senos venosos durales que drenan hacia ganglios cervicales profundos, cuestionando la idea de un SNC sin drenaje linfático [15].

---

## 4. Sistema ventricular y líquido cefalorraquídeo (LCR)

```mermaid
graph LR
  VL[Ventrículos laterales<br/>astas frontal, temporal, occipital, cuerpo, atrio] -->|Agujeros interventriculares de Monro| V3[Tercer ventrículo]
  V3 -->|Acueducto cerebral de Silvio| V4[Cuarto ventrículo]
  V4 -->|Agujero de Magendie medial<br/>Agujeros de Luschka laterales| SA[Espacio subaracnoideo<br/>cisternas]
  V4 --> CC[Conducto central de la médula]
  SA --> GA[Granulaciones aracnoideas → senos venosos]
  SA --> LM[Linfáticos meníngeos / vainas de nervios craneales]
```

- **Producción:** mayoritariamente por los **plexos coroideos** (ventrículos laterales, techo del III y IV), estimados en ~2/3–80 % del total; el resto procede de fuentes extracoroideas (líquido intersticial, epéndimo, capilares). La contribución exacta está en debate [9, 10].
- **Circulación y reabsorción:** el flujo depende sobre todo de la onda de pulso arterial, modulada por respiración, postura y presión venosa yugular. Además de las vellosidades aracnoideas, hay drenaje sustancial por vainas de nervios craneales y espinales, lámina cribosa (hacia linfáticos nasales) y adventicia arterial [9].
- **Composición:** prácticamente acelular, con poca proteína (~0,2–0,4 g/L), glucosa ~60 % de la plasmática (valores clínicos de manual [12]).
- **Funciones:** amortiguación mecánica (flotación: el encéfalo de ~1,3 kg "pesa" decenas de gramos sumergido), homeostasis del líquido intersticial, transporte de señales y eliminación de metabolitos; relevante en el desarrollo cerebral [9].
- **Clínica:** hidrocefalia obstructiva (estenosis del acueducto, tumores de fosa posterior) vs. comunicante (fallo de reabsorción); hidrocefalia normotensiva del adulto (triada de Hakim: marcha, demencia, incontinencia).

---

## 5. Sistema glinfático

Propuesto por Iliff, Nedergaard y colaboradores (2012) en ratón [16]:

1. El LCR del espacio subaracnoideo entra al parénquima por los **espacios periarteriales** (paravasculares) de las arterias penetrantes, impulsado por la pulsatilidad arterial.
2. Atraviesa el parénquima favorecido por los canales de agua **acuaporina-4 (AQP4)** de los pies astrocitarios perivasculares y se mezcla con el líquido intersticial.
3. Sale por los **espacios perivenosos** hacia el espacio subaracnoideo/linfáticos meníngeos y cervicales.

Datos clave del trabajo original: los ratones sin AQP4 mostraron entrada de LCR más lenta y una **reducción de ~70 % del aclaramiento de solutos intersticiales**, incluida la β-amiloide soluble [16]. Trabajos posteriores del mismo grupo relacionaron el aumento del flujo con el sueño. **Cautela:** la mayor parte de la evidencia es en roedores; el papel cuantitativo en humanos, la existencia de flujo convectivo masivo frente a difusión, y su contribución a la enfermedad de Alzheimer siguen debatiéndose.

---

## 6. Irrigación arterial

### 6.1 Aportes

- **Sistema carotídeo (anterior):** arterias carótidas internas (ACI) → oftálmica, comunicante posterior, coroidea anterior, y terminación en **cerebral anterior (ACA)** y **cerebral media (ACM)**. Aporta ~2/3 o más del flujo hemisférico.
- **Sistema vertebrobasilar (posterior):** arterias vertebrales → PICA (cerebelosa posteroinferior), espinales → se unen en la **arteria basilar** → AICA, ramas pontinas, cerebelosa superior (SCA) → bifurcación en **cerebrales posteriores (ACP)**.

### 6.2 Polígono de Willis

Anastomosis en la base del encéfalo (alrededor del quiasma y la hipófisis) formada por: ACA (segmento A1) derecha e izquierda + **comunicante anterior**; ACI terminales; **comunicantes posteriores**; ACP (segmento P1).

```mermaid
graph TD
  ACoA((Comunicante anterior)) --- ACAd[ACA dcha A1]
  ACoA --- ACAi[ACA izda A1]
  ACAd --- ACId[ACI dcha]
  ACAi --- ACIi[ACI izda]
  ACId --> ACMd[ACM dcha]
  ACIi --> ACMi[ACM izda]
  ACId --- PCoAd[Comunicante post. dcha]
  ACIi --- PCoAi[Comunicante post. izda]
  PCoAd --- ACPd[ACP dcha P1]
  PCoAi --- ACPi[ACP izda P1]
  ACPd --- BA[Basilar]
  ACPi --- BA
  BA --- VA[Vertebrales]
```

**Variabilidad:** el polígono "completo de libro" es inconstante. En estudios con angio-RM las cifras de polígono completo oscilan aproximadamente entre ~20 % y ~50 % según la población, edad, sexo y técnica; por ejemplo, un estudio de gemelos halló configuración anterior completa en el 45 % [17], y en un gran estudio de varones chinos sanos la variación fue "fenómeno común" [18]. Variantes típicas: hipoplasia/aplasia de A1 o de comunicantes, **ACP fetal** (origen dominante desde la ACI).

### 6.3 Territorios vasculares

| Arteria | Territorio | Síndrome de oclusión típico |
|---|---|---|
| **ACA** | Cara medial de lóbulos frontal y parietal (hasta el surco parietooccipital), 2/3 anteriores del cuerpo calloso, lóbulo paracentral; vía la a. recurrente de Heubner: cabeza del caudado, brazo anterior de la cápsula interna | Paresia/hipoestesia de pierna contralateral > brazo; abulia, incontinencia, mutismo acinético (bilateral) |
| **ACM** | Mayor parte de la convexidad lateral (frontal, parietal, temporal), ínsula; **arterias lenticuloestriadas** → putamen, pálido lateral, brazo posterior/rodilla de cápsula interna | Hemiparesia/hemihipoestesia contralateral cara-brazo > pierna; afasia (hemisferio dominante), heminegligencia (no dominante), hemianopsia |
| **ACP** | Lóbulo occipital, cara inferomedial del temporal (hipocampo), esplenio; ramas tálamo-perforantes y tálamo-geniculadas → tálamo, mesencéfalo | Hemianopsia homónima contralateral (con respeto macular), alexia sin agrafia (izq.), alteraciones de memoria, síndromes talámicos |
| **Coroidea anterior** | Brazo posterior de la cápsula interna, cola del caudado, hipocampo, plexo coroideo, tracto óptico | Hemiparesia, hemihipoestesia, hemianopsia |
| **Basilar/vertebrales, PICA, AICA, SCA** | Tronco del encéfalo y cerebelo | p. ej., síndrome bulbar lateral de Wallenberg (PICA/vertebral), síndrome de enclaustramiento ("locked-in", basilar) |

**Zonas limítrofes (watershed):** fronteras entre territorios ACA–ACM y ACM–ACP; vulnerables a hipoperfusión global.

**Drenaje venoso:** venas superficiales corticales → senos durales (sagital superior); sistema profundo (venas cerebrales internas → vena de Galeno → seno recto) → confluencia de los senos → transversos → sigmoideos → yugulares internas.

---

## 7. Barrera hematoencefálica (BHE)

Interfase entre sangre y parénquima a nivel de los capilares cerebrales. Componentes de la **unidad neurovascular** [19]:

| Componente | Papel |
|---|---|
| **Células endoteliales** no fenestradas | Unidas por **uniones estrechas** (claudina-5, ocludina, ZO-1) y adherentes; muy pocas vesículas de transcitosis; alta densidad mitocondrial |
| **Lámina basal** | Matriz extracelular compartida |
| **Pericitos** | Inducción y mantenimiento de la barrera, regulación del flujo capilar |
| **Pies astrocitarios** | Envuelven casi todo el capilar; expresan AQP4 y Kir4.1; inducen propiedades de barrera |
| Microglía y neuronas | Señalización en la unidad neurovascular |

**Barrera física + barrera de transporte + barrera metabólica** [19]: difusión libre solo para moléculas pequeñas lipófilas y gases; transportadores de nutrientes (GLUT1 para glucosa, LAT1 para aminoácidos grandes neutros), transcitosis mediada por receptor (transferrina, insulina), y bombas de eflujo (P-glicoproteína/ABCB1, BCRP) que expulsan muchos fármacos. La BHE es el principal obstáculo para la farmacoterapia del SNC.

Existen también la **barrera hemato-LCR** (epitelio de plexos coroideos, con uniones estrechas en el epitelio, no en el endotelio fenestrado) y la barrera aracnoidea.

**Órganos circunventriculares** (sin BHE, capilares fenestrados): área postrema (quimiorreceptora del vómito), órgano vasculoso de la lámina terminal (OVLT, osmorrecepción), órgano subfornical (sed, angiotensina II), eminencia media y neurohipófisis (neurosecreción), glándula pineal; órgano subcomisural.

---

## Referencias

1. Hartmann P, Ramseier A, Gudat F, Mihatsch MJ, Polasek W (1994). [Peso normal del cerebro en adultos en relación con la edad, sexo, talla y peso corporal]. *Pathologe* 15(3):165–170. PubMed: https://pubmed.ncbi.nlm.nih.gov/8072950/ (verificado: medias 1.336 g varones / 1.198 g mujeres, >8.000 autopsias).
2. Dekaban AS, Sadowsky D (1978). Changes in brain weights during the span of human life: relation of brain weights to body heights and body weights. *Annals of Neurology* 4(4):345–356. DOI: 10.1002/ana.410040410
3. Raichle ME (2010). Two views of brain function. *Trends in Cognitive Sciences* 14(4):180–190. DOI: 10.1016/j.tics.2010.01.008 (cita del ~2 % de peso / ~20 % de energía, atribuida a Clarke & Sokoloff 1999).
4. Raichle ME, Gusnard DA (2002). Appraising the brain's energy budget. *PNAS* 99(16):10237–10239. DOI: 10.1073/pnas.172399499 — https://pmc.ncbi.nlm.nih.gov/articles/PMC124895
5. Azevedo FAC, Carvalho LRB, Grinberg LT, et al., Herculano-Houzel S (2009). Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain. *J Comp Neurol* 513(5):532–541. DOI: 10.1002/cne.21974 — https://pubmed.ncbi.nlm.nih.gov/19226510/ ; cifra cerebelosa en BioNumbers: https://bionumbers.hms.harvard.edu/bionumber.aspx?id=106322
6. Van Essen DC, Glasser MF, Dierker DL, Harwell J, Coalson T (2012). Parcellations and hemispheric asymmetries of human cerebral cortex analyzed on surface-based atlases. *Cerebral Cortex* 22(10):2241–2262. DOI: 10.1093/cercor/bhr291
7. Sereno MI, Diedrichsen J, Tachrount M, Testa-Silva G, d'Arceuil H, De Zeeuw C (2020). The human cerebellum has almost 80% of the surface area of the neocortex. *PNAS* 117(32):19538–19543. https://pmc.ncbi.nlm.nih.gov/articles/PMC7431020
8. Fischl B, Dale AM (2000). Measuring the thickness of the human cerebral cortex from magnetic resonance images. *PNAS* 97(20):11050–11055. DOI: 10.1073/pnas.200033797
9. Sakka L, Coll G, Chazal J (2011). Anatomy and physiology of cerebrospinal fluid. *European Annals of Otorhinolaryngology, Head and Neck Diseases* 128(6):309–316. DOI: 10.1016/j.anorl.2011.03.002
10. Revisiones en *Fluids and Barriers of the CNS* sobre tasas de producción de LCR (0,3–0,6 mL/min según método) y aporte coroideo (~2/3): https://pmc.ncbi.nlm.nih.gov/articles/PMC2412840 ; https://link.springer.com/article/10.1186/1743-8454-5-10
11. Ge Y, Grossman RI, Babb JS, Rabin ML, Mannon LJ, Kolson DL (2002). Age-related total gray matter and white matter changes in normal adult brain. Part I: volumetric MR imaging analysis. *AJNR Am J Neuroradiol* 23(8):1327–1333. https://pmc.ncbi.nlm.nih.gov/articles/PMC7976241 ; y Westlye LT et al. (2010). Life-span changes of the human brain white matter: DTI and volumetry. *Cerebral Cortex* 20(9):2055–2068. https://pubmed.ncbi.nlm.nih.gov/20032062/
12. Purves D, Augustine GJ, Fitzpatrick D, et al. *Neuroscience*, 6.ª ed. Oxford University Press/Sinauer, 2018.
13. Kandel ER, Koester JD, Mack SH, Siegelbaum SA (eds.). *Principles of Neural Science*, 6.ª ed. McGraw-Hill, 2021.
14. Zilles K (2018). Brodmann: a pioneer of human brain mapping—his impact on concepts of cortical organization. *Brain* 141(11):3262–3278. DOI: 10.1093/brain/awy273
15. Louveau A, Smirnov I, Keyes TJ, et al., Kipnis J (2015). Structural and functional features of central nervous system lymphatic vessels. *Nature* 523(7560):337–341. DOI: 10.1038/nature14432
16. Iliff JJ, Wang M, Liao Y, et al., Nedergaard M (2012). A paravascular pathway facilitates CSF flow through the brain parenchyma and the clearance of interstitial solutes, including amyloid β. *Science Translational Medicine* 4(147):147ra111. DOI: 10.1126/scitranslmed.3003748
17. Estudio de gemelos sobre variantes del polígono de Willis (*Twin Research and Human Genetics*, Cambridge University Press, 2018): "Are the variants of the circle of Willis determined by genetic or environmental factors? Results of a twin study and review of the literature". https://www.cambridge.org/core/product/435A69FA89914F4404A8A6DD3A0F3155/core-reader
18. MRA study on variation of the circle of Willis in healthy Chinese male adults (2014). https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4299360/
19. Abbott NJ, Patabendige AAK, Dolman DEM, Yusof SR, Begley DJ (2010). Structure and function of the blood–brain barrier. *Neurobiology of Disease* 37(1):13–25. DOI: 10.1016/j.nbd.2009.07.030
