# Esquema de datos del atlas 3D

Los archivos `info-*.js` de esta carpeta rellenan `window.BRAIN_INFO` con la ficha de cada estructura
del modelo 3D. **Todo el contenido debe salir de los markdowns del repositorio** (`01-anatomia/`,
`02-celular/`, `03-conectomica/`, `04-funcional/`, `05-recursos/`). No inventar cifras: si un dato no
está en los markdowns, se omite.

## Formato de cada archivo

```js
window.BRAIN_INFO = window.BRAIN_INFO || {};
Object.assign(window.BRAIN_INFO, {
  "id_de_la_lista": {
    en: "English name",
    short: "Resumen en una línea (máx. 160 caracteres).",
    description: "2 a 4 frases: qué es, dónde está, por qué importa.",
    functions: ["3 a 6 viñetas cortas"],
    connections: ["2 a 5 viñetas: aferencias, eferencias, circuitos (opcional)"],
    clinical: ["2 a 5 viñetas: lesiones, síndromes, enfermedades (opcional)"],
    facts: [{ k: "Área de Brodmann", v: "4" }, { k: "Irrigación", v: "ACM y ACA" }],
    related: ["ids", "de", "esta", "lista"],
    source: "01-anatomia/02-corteza-cerebral-lobulos.md"
  }
});
```

Reglas:
- Español neutro, frases completas, sin markdown dentro de los textos (ni `**`, ni enlaces).
- `id` exactamente como en la lista maestra. No añadir ni quitar ids. No incluir el campo `name`.
- `facts`: 2 a 6 pares clave–valor con datos concretos (Brodmann, irrigación, neurotransmisor, cifras con su fuente).
- `related`: 2 a 6 ids de la lista maestra (cualquier categoría).
- `source`: ruta del markdown principal del que sale la ficha (puede ser una lista separada por `; `).
- JS válido: comillas dobles, escapar comillas internas, sin comas finales problemáticas. Validar con `node --check`.

## Lista maestra de ids

### Corteza: lóbulos
cortex (Corteza cerebral) · frontal (Lóbulo frontal) · parietal (Lóbulo parietal) · temporal (Lóbulo temporal) ·
occipital (Lóbulo occipital) · limbic (Lóbulo límbico) · insula (Ínsula)

### Corteza: áreas funcionales
m1 (Corteza motora primaria, M1) · premotor (Corteza premotora PMd/PMv) · sma (Área motora suplementaria y pre-AMS) ·
fef (Campos oculares frontales) · broca (Área de Broca, giro frontal inferior BA 44/45) · dlpfc (CPF dorsolateral BA 9/46) ·
dmpfc (CPF dorsomedial, BA 9 medial) · vlpfc (CPF ventrolateral, pars orbitalis BA 47) · ofc (Corteza orbitofrontal BA 11) ·
vmpfc (CPF ventromedial BA 10m/11m) · frontopolar (Polo frontal BA 10) · acc (Corteza cingulada anterior BA 24/32/33/25) ·
pcc (Corteza cingulada posterior BA 23/31) · retrosplenial (Corteza retrosplenial BA 26/29/30) ·
entorhinal (Corteza entorrinal y uncus BA 28/34) · parahippocampal (Giro parahipocampal: perirrinal y parahipocampal BA 35/36) ·
s1 (Corteza somatosensorial primaria BA 3/1/2) · operculum (Opérculo subcentral: S2 y corteza gustativa BA 43) ·
spl (Lóbulo parietal superior y surco intraparietal BA 5/7) · precuneus (Precúneo BA 7 medial) · smg (Giro supramarginal BA 40) ·
angular (Giro angular BA 39) · a1 (Corteza auditiva primaria, giro de Heschl BA 41/42) · stg (Giro temporal superior BA 22) ·
wernicke (Área de Wernicke, BA 22 posterior) · mtg (Giro temporal medio BA 21) · itg (Giro temporal inferior BA 20) ·
fusiform (Giro fusiforme BA 37) · temporal_pole (Polo temporal BA 38) · v1 (Corteza visual primaria BA 17) ·
v2v3 (Áreas visuales V2 y V3, BA 18) · v4 (Área visual V4) · v5mt (Área visual V5/MT) ·
visual_assoc (Corteza visual de asociación: LOC y BA 19) · insula_ant (Ínsula anterior) · insula_post (Ínsula posterior)

### Áreas de Brodmann (claves del mapa)
ba3 (áreas 3, 1 y 2) · ba4 · ba5 · ba6 · ba7 · ba8 · ba9 · ba10 · ba11 · ba17 · ba18 · ba19 · ba20 · ba21 · ba22 · ba23 ·
ba24 (24 y 33) · ba25 · ba28 (28 y 34) · ba29 (26, 29 y 30) · ba31 · ba32 · ba36 (35 y 36) · ba37 · ba38 · ba39 · ba40 ·
ba41 (41 y 42) · ba43 · ba44 · ba45 · ba46 · ba47 · ba_insula (ínsula: 13–16 y 52)

### Redes funcionales
networks (grupo: redes cerebrales intrínsecas) · net_default · net_salience · net_frontoparietal · net_dorsal_attention ·
net_ventral_attention · net_somatomotor · net_visual · net_limbic · net_language

### Ganglios basales y prosencéfalo basal
basal_ganglia (grupo) · caudate (Núcleo caudado) · putamen · globus_pallidus (Globo pálido) · gpe (Globo pálido externo) ·
gpi (Globo pálido interno) · accumbens (Núcleo accumbens) · subthalamic (Núcleo subtalámico) · substantia_nigra (Sustancia negra) ·
claustrum (Claustro) · basal_forebrain (Núcleo basal de Meynert) · septum (Núcleos septales y banda diagonal)

### Diencéfalo
diencephalon (grupo) · thalamus (Tálamo) · th_anterior (Núcleo anterior) · th_md (Núcleo mediodorsal) ·
th_vavl (Núcleos ventral anterior y ventral lateral) · th_vp (Núcleos ventrales posteriores VPL/VPM) ·
th_lp (Núcleos lateral dorsal y lateral posterior) · th_pulvinar (Pulvinar) · th_lgn (Cuerpo geniculado lateral) ·
th_mgn (Cuerpo geniculado medial) · hypothalamus (Hipotálamo) · mammillary (Cuerpos mamilares) · pituitary (Hipófisis) · pineal (Glándula pineal)

### Sistema límbico y comisuras
limbic_system (grupo) · hippocampus (Hipocampo) · amygdala (Amígdala) · fornix (Fórnix) · corpus_callosum (Cuerpo calloso)

### Ventrículos
ventricles (grupo: sistema ventricular y LCR) · lateral_ventricle (Ventrículos laterales) · third_ventricle (Tercer ventrículo) ·
fourth_ventricle (Cuarto ventrículo y acueducto)

### Tronco del encéfalo
brainstem (grupo) · midbrain (Mesencéfalo) · pons (Protuberancia) · medulla (Bulbo raquídeo) ·
superior_colliculus (Colículo superior) · inferior_colliculus (Colículo inferior) · red_nucleus (Núcleo rojo) ·
vta (Área tegmental ventral) · locus_coeruleus (Locus coeruleus) · raphe (Núcleos del rafe) ·
ppn (Núcleos pedunculopontino y laterodorsal tegmental) · inferior_olive (Oliva inferior)

### Cerebelo
cerebellum (grupo) · cb_anterior (Lóbulo anterior) · cb_posterior (Lóbulo posterior: hemisferios, Crus I/II) ·
cb_vermis (Vermis) · cb_flocculonodular (Lóbulo floculonodular) · dentate (Núcleo dentado) ·
interposed (Núcleo interpósito: emboliforme y globoso) · fastigial (Núcleo fastigio)

### Pares craneales
cranial_nerves (grupo) · cn1 (I Olfatorio: bulbo y tracto) · cn2 (II Óptico y quiasma) · cn3 (III Oculomotor) · cn4 (IV Troclear) ·
cn5 (V Trigémino) · cn6 (VI Abducens) · cn7 (VII Facial) · cn8 (VIII Vestibulococlear) · cn9 (IX Glosofaríngeo) ·
cn10 (X Vago) · cn11 (XI Accesorio) · cn12 (XII Hipogloso)

### Sustancia blanca (clasificación de Meynert)
tracts (grupo: sustancia blanca) · assoc_fibers (grupo: fibras de asociación) · commissural_fibers (grupo: fibras comisurales) ·
projection_fibers (grupo: fibras de proyección) · arcuate (Fascículo arqueado) · slf1 (SLF I) · slf2 (SLF II) · slf3 (SLF III) ·
ilf (Fascículo longitudinal inferior) · ifof (Fascículo fronto-occipital inferior) · uncinate (Fascículo uncinado) ·
cingulum (Cíngulo) · fat (Fascículo frontal oblicuo) · mdlf (Fascículo longitudinal medio) · vof (Fascículo occipital vertical) ·
anterior_commissure (Comisura anterior) · cst (Tracto corticoespinal) · internal_capsule (Corona radiada y cápsula interna) ·
thalamic_radiation (Radiación talámica anterior) · optic_radiation (Vía óptica: tracto, CGL y radiación óptica con asa de Meyer) ·
cerebellar_peduncles (Pedúnculos cerebelosos)

### Sistemas neuromoduladores
neuromodulators (grupo) · sys_dopamine · sys_serotonin · sys_noradrenaline · sys_acetylcholine · sys_histamine · sys_orexin

### Irrigación
vascular (grupo: irrigación arterial) · art_aca (Arteria cerebral anterior) · art_mca (Arteria cerebral media) ·
art_pca (Arteria cerebral posterior) · art_vertebrobasilar (Sistema vertebrobasilar: basilar, vertebrales, PICA, AICA, SCA) ·
art_ica (Arteria carótida interna) · willis (Polígono de Willis) · watershed (Zonas limítrofes)

### Vista de neuronas
neurons (Neuronas del encéfalo: recuento y distribución)
