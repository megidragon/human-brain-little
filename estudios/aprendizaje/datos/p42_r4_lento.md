# Batería de aprendizaje general · p42_r4_lento

Plantilla `estudios\aprendizaje\datos\estado_p40_r4_e0.1`, escala 0.1, ensayo de la guía `ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.6,pcn=0.5,nuc=5,cfw=0.1,col=0.15,auds=0.02,trig=0.15`.  Bloques de 120 s; todo entra por los sentidos del cuerpo.

- **act**: cuánto cambia el reparto de la actividad entre las neuronas de la región respecto del primer reposo, dividido entre lo que cambia de un reposo al siguiente (1 = como el azar).
- **sin**: dispersión, entre las neuronas de la región, del cambio medio de sus sinapsis plásticas excitadoras de entrada, dividida entre la del reposo (1 = como sin hacer nada).  Si unas neuronas aprenden y otras no, sube.
- **neto**: cambio medio con signo de cada vía que llega a la región, entre el del reposo.
- **r**: correlación, entre neuronas, de cuánto se activó cada una con cuánto cambiaron sus entradas.

## Por bloque

| Bloque | Regiones más activadas (act) | Regiones cuyas sinapsis más cambian (sin; n = neto) |
|---|---|---|
| música: melodía con compás | tal.pulvinar ×3.6, hpt.mnpo ×3.6, tal.lm ×3.4, tal.vpmpc ×3.3, tal.vpm ×3.0, bul.rafe_magno ×3.0, tal.lp ×2.9, tal.an ×2.8, tal.trn ×2.5, bul.prebotzinger ×2.2 | mes.ci ×1.6, tal.an ×1.6 (n ×2) |
| tono que anuncia dulce | bul.rafe_magno ×6.1, tal.lm ×5.7, tal.pulvinar ×5.6, tal.vpmpc ×5.2, tal.lp ×4.7, tal.vpm ×4.5, tal.an ×3.9, bul.deglucion ×3.6, tal.trn ×3.6, mes.rafe_mediano ×3.3 | cbl.verm_post ×1215.7 (n ×17781), cbl.VI ×656.0 (n ×10088), cbl.X ×591.8 (n ×7358), cbl.crusI ×500.3 (n ×6350), cbl.VIII ×303.0 (n ×5303), cbl.VIIB ×577.3 (n ×5161), gb.stn ×259.6 (n ×4683), cbl.crusII ×601.9 (n ×3834), cbl.IX ×588.3 (n ×3124), cbl.zonas ×336.2 (n ×2470) |
| tono que anuncia dolor | tal.vpmpc ×6.0, tal.lm ×5.9, tal.pulvinar ×5.7, tal.vpm ×4.8, tal.lp ×4.7, tal.an ×4.3, bul.prebotzinger ×3.9, tal.vpl ×3.9, tal.mgn ×3.8, bul.rafe_magno ×3.6 | cbl.verm_post ×47.4 (n ×740), gb.stn ×64.1 (n ×358), cbl.VI ×27.0 (n ×315), cbl.X ×21.5 (n ×310), cbl.crusI ×20.8 (n ×182), cbl.VIIB ×20.0 (n ×181), cbl.VIII ×15.3 (n ×162), cbl.crusII ×19.1 (n ×138), cbl.zonas ×14.5 (n ×110), gb.vta ×33.7 (n ×109) |
| tono y soplo en la cara | tal.lm ×8.4, tal.vpmpc ×7.9, tal.pulvinar ×7.6, tal.lp ×6.5, tal.vpm ×6.0, tal.an ×5.5, tal.vpl ×4.7, tal.mgn ×4.5, bul.prebotzinger ×4.5, tal.trn ×4.0 | tal.lp ×44.0, cbl.verm_post ×2.9 (n ×37), cbl.X ×1.2 (n ×15), cbl.VI ×1.1 (n ×14), cla.claustro ×6.7, gb.stn ×0.6 (n ×12), cbl.VIII ×0.9 (n ×8), cbl.crusI ×1.4 (n ×7), cbl.zonas ×0.8 (n ×7), cbl.verm_ant ×1.3 (n ×6) |
| rejillas, una premiada | tal.lm ×9.4, tal.pulvinar ×9.4, tal.vpmpc ×9.2, bul.rafe_magno ×8.7, tal.lp ×7.8, tal.vpm ×6.5, tal.an ×6.4, bul.prebotzinger ×5.2, tal.lgn ×5.1, tal.vpl ×5.0 | cbl.verm_post ×725.6 (n ×10070), cbl.X ×294.1 (n ×4401), cbl.VI ×271.3 (n ×3578), gb.stn ×174.1 (n ×3472), gb.vta ×280.3 (n ×2465), cbl.VIII ×213.9 (n ×2187), cbl.zonas ×237.7 (n ×1988), cbl.VIIB ×238.6 (n ×1647), cbl.verm_ant ×272.8 (n ×1328), cbl.crusI ×249.9 (n ×1169) |
| vibración, presión y caricia | tal.lm ×9.7, tal.pulvinar ×9.6, tal.vpmpc ×8.9, tal.lp ×8.3, tal.an ×6.8, tal.vpm ×6.3, bul.prebotzinger ×5.4, tal.vpl ×5.0, tal.mgn ×4.8, bul.rafe_magno ×4.7 | cbl.verm_post ×379.8 (n ×5743), cbl.X ×157.7 (n ×2486), gb.vta ×374.1 (n ×2077), gb.stn ×127.4 (n ×2073), cbl.VI ×163.6 (n ×1934), cbl.VIII ×117.0 (n ×1217), cbl.zonas ×140.8 (n ×1210), cbl.crusI ×108.8 (n ×1040), cbl.VIIB ×143.7 (n ×996), amg.itc ×87.4 (n ×802) |
| movimiento guiado por el maestro (andar y comer) | tal.lm ×63.6, tal.pulvinar ×57.9, tal.lp ×48.4, bul.oliva ×43.2, tal.vpmpc ×29.5, tal.an ×27.5, hpt.vmh ×25.3, hpt.mnpo ×18.0, tal.vpm ×17.1, bul.rafe_magno ×13.5 | cbl.verm_post ×549.0 (n ×6082), gb.vta ×766.9 (n ×3679), cbl.zonas ×367.1 (n ×3149), cbl.X ×249.2 (n ×2819), gb.stn ×173.4 (n ×2106), cbl.VI ×331.3 (n ×1957), amg.itc ×133.9 (n ×1503), cbl.VIII ×169.3 (n ×1226), cbl.crusII ×203.6 (n ×1171), cbl.IX ×325.5 (n ×1100) |
| episodios de varios sentidos | tal.lm ×358.4, tal.pulvinar ×258.2, tal.lp ×235.5, tal.an ×180.3, tal.vpmpc ×148.0, tal.mgn ×103.3, tal.vpm ×75.0, tal.vpl ×71.2, hpt.mnpo ×59.7, hpt.tmn ×33.7 | pon.frp ×59.4 (n ×166), cbl.verm_post ×15.3 (n ×163), gb.vta ×32.6 (n ×127), cbl.zonas ×15.3 (n ×120), tal.lp ×36.9, cbl.crusI ×10.0 (n ×52), cbl.X ×13.2 (n ×51), amg.itc ×4.9 (n ×47), cbl.crusII ×23.4 (n ×20), cbl.IX ×13.8 (n ×45) |
| giros con flujo óptico | tal.an ×68.7, tal.lm ×59.8, tal.mgn ×52.7, tal.pulvinar ×49.0, tal.lp ×45.3, tal.vpmpc ×42.7, hpt.tmn ×29.0, tal.vpm ×28.7, bul.rafe_magno ×27.1, tal.vpl ×24.6 | cla.claustro ×4.9, sal.facial ×2.4 (n ×3), hpt.vmh ×2.0 (n ×2), tal.lm ×1.6, amg.cel ×1.5, tal.an ×1.4 (n ×3) |
| emparejamiento diferido | bul.rafe_magno ×25.6, mes.ppn ×6.0, mes.rafe_mediano ×5.9, cbl.zonas ×4.6, bul.prebotzinger ×4.6, tal.vpmpc ×4.4, hpt.tmn ×4.1, bul.deglucion ×4.0, mes.rafe_dorsal ×3.8, tal.an ×3.7 | cbl.verm_post ×365.9 (n ×3273), cbl.VIIB ×301.5 (n ×2107), amg.itc ×89.8 (n ×1572), cbl.X ×229.6 (n ×1553), gb.vta ×339.8 (n ×1536), cbl.IX ×180.6 (n ×1213), gb.stn ×130.9 (n ×1160), cbl.VIII ×254.4 (n ×1130), cbl.crusI ×270.4 (n ×1078), cbl.verm_ant ×196.2 (n ×943) |
| olores, sabores y malestar | tal.lm ×34.5, tal.pulvinar ×32.9, tal.lp ×29.0, tal.an ×27.5, tal.vpmpc ×25.8, tal.vpm ×14.4, tal.mgn ×14.1, bul.deglucion ×13.2, bul.rafe_magno ×12.2, tal.vpl ×8.8 | gb.vta ×616.5 (n ×3415), cbl.verm_post ×348.2 (n ×3289), cbl.VIIB ×268.1 (n ×2757), cbl.VI ×368.8 (n ×2311), cbl.IX ×163.7 (n ×2204), amg.itc ×183.2 (n ×1940), cbl.X ×212.1 (n ×1624), cbl.crusI ×260.0 (n ×1205), gb.stn ×153.0 (n ×1097), cbl.VIII ×245.3 (n ×960) |
| cara, voz y caricias | tal.lm ×77.6, tal.an ×70.4, tal.vpmpc ×65.3, tal.pulvinar ×64.4, tal.lp ×55.6, tal.mgn ×40.5, tal.vpm ×34.8, tal.vpl ×26.8, mes.ppn ×19.4, bul.rafe_magno ×18.5 | cbl.IX ×18.7 (n ×170), cbl.VI ×27.5 (n ×160), gb.vta ×42.0 (n ×138), cbl.crusI ×24.6 (n ×126), gb.stn ×28.8 (n ×104), tal.lp ×37.0, amg.itc ×11.9 (n ×71), cbl.crusII ×19.2 (n ×59), cbl.VIIB ×16.0 (n ×48), cbl.verm_post ×19.5 (n ×41) |
| sueño | tal.vpmpc ×1091.8, tal.pulvinar ×1066.6, tal.lm ×1058.4, tal.an ×1039.3, tal.va ×975.9, tal.vpm ×960.5, hpt.mamilar ×957.4, tal.lp ×884.8, ctx.temporal_pole ×880.0, amg.itc ×781.1 | cbl.VIIB ×194.4 (n ×5128), cbl.crusI ×252.3 (n ×4214), cbl.VI ×258.8 (n ×3351), cbl.crusII ×311.7 (n ×2989), cbl.VIII ×124.2 (n ×2473), cbl.IX ×176.2 (n ×1868), cbl.ant ×156.4 (n ×1598), cbl.verm_ant ×151.7 (n ×1467), gb.vta ×116.5 (n ×1401), cbl.verm_post ×155.0 (n ×967) |

## Por región

| Región | Neuronas | Sinapsis plásticas exc. | Mayor act (×) | En | Bloques activada | Mayor sin (×) | En | Bloques con cambio | Mayor neto (×) | r en su bloque más activo |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---:|
| amg.bla | 300 | 18664 | 3.8 | movimiento | 2 | 4.15 | apetitivo | 6 | 1.4 | -0.46 |
| amg.cel | 40 | 239 | 1.6 | episodica | 2 | 12.47 | olfato_gusto | 11 | 4.2 | +0.08 |
| amg.cem | 40 | 309 | 1.2 | movimiento | 0 | 0.86 | musica | 0 | 0.7 | +0.41 |
| amg.come | 60 | 594 | 0.4 | espacial | 0 | 1.92 | miedo | 5 | 2.5 | -0.01 |
| amg.itc | 20 | 240 | 2.6 | movimiento | 2 | 183.24 | olfato_gusto | 10 | 1939.8 | +0.04 |
| bul.cuneiforme | 50 | 0 | 3.3 | tacto | 2 | - | - | - | - | - |
| bul.cvlm | 12 | 0 | 0.5 | social | 0 | - | - | - | - | - |
| bul.deglucion | 32 | 0 | 13.2 | olfato_gusto | 5 | - | - | - | - | - |
| bul.frb | 80 | 547 | 0.8 | social | 0 | 0.14 | tacto | 0 | 0.1 | +0.21 |
| bul.gracil | 40 | 0 | 7.3 | movimiento | 2 | - | - | - | - | - |
| bul.lrn | 50 | 0 | 1.3 | olfato_gusto | 0 | - | - | - | - | - |
| bul.nts | 80 | 100 | 6.5 | movimiento | 12 | 111.62 | olfato_gusto | 11 | 2356.5 | +1.00 |
| bul.oliva | 180 | 0 | 43.2 | movimiento | 5 | - | - | - | - | - |
| bul.prebotzinger | 16 | 0 | 6.1 | episodica | 12 | - | - | - | - | - |
| bul.rafe_magno | 16 | 0 | 27.1 | espacial | 12 | - | - | - | - | - |
| bul.rafe_palido | 16 | 0 | 4.2 | tacto | 7 | - | - | - | - | - |
| bul.rvlm | 16 | 0 | 3.1 | social | 11 | - | - | - | - | - |
| bul.trigemino | 50 | 0 | 1.1 | apetitivo | 0 | - | - | - | - | - |
| cbl.IX | 38352 | 113996 | 0.5 | movimiento | 0 | 588.34 | apetitivo | 11 | 3124.3 | -0.24 |
| cbl.VI | 63924 | 192000 | 0.6 | movimiento | 0 | 655.95 | apetitivo | 11 | 10087.9 | -0.07 |
| cbl.VIIB | 44746 | 132000 | 0.5 | movimiento | 0 | 577.26 | apetitivo | 11 | 5161.3 | +0.17 |
| cbl.VIII | 57532 | 174000 | 0.7 | movimiento | 0 | 303.03 | apetitivo | 11 | 5302.5 | +0.19 |
| cbl.X | 25570 | 78000 | 1.5 | espacial | 2 | 591.80 | apetitivo | 11 | 7357.8 | +0.25 |
| cbl.ant | 63924 | 192000 | 0.7 | movimiento | 0 | 602.15 | sueno | 11 | 1597.9 | +0.33 |
| cbl.crusI | 121456 | 366000 | 0.5 | movimiento | 0 | 500.26 | apetitivo | 11 | 6350.0 | +0.17 |
| cbl.crusII | 108668 | 323991 | 0.7 | movimiento | 0 | 601.88 | apetitivo | 11 | 3834.5 | +0.44 |
| cbl.dentado | 120 | 0 | 1.6 | olfato_gusto | 6 | - | - | - | - | - |
| cbl.fastigio | 42 | 0 | 1.9 | episodica | 3 | - | - | - | - | - |
| cbl.interpuesto | 52 | 0 | 1.6 | episodica | 1 | - | - | - | - | - |
| cbl.verm_ant | 51140 | 156000 | 1.4 | episodica | 0 | 453.87 | apetitivo | 11 | 1957.9 | +0.12 |
| cbl.verm_post | 63924 | 192000 | 1.1 | movimiento | 0 | 1215.67 | apetitivo | 11 | 17781.2 | -0.05 |
| cbl.zonas | 560 | 800000 | 10.1 | movimiento | 10 | 367.06 | movimiento | 11 | 3148.6 | +0.92 |
| cla.claustro | 80 | 1720 | 0.5 | movimiento | 0 | 7.21 | miedo | 6 | 1.6 | +0.01 |
| ctx.a1 | 1278 | 46816 | 6.7 | movimiento | 10 | 1.31 | apetitivo | 0 | 1.9 | +0.08 |
| ctx.acc | 3998 | 264790 | 6.2 | movimiento | 9 | 1.50 | apetitivo | 1 | 2.3 | -0.02 |
| ctx.angular | 4798 | 244775 | 5.8 | movimiento | 9 | 1.41 | apetitivo | 1 | 2.1 | +0.01 |
| ctx.broca | 3200 | 170656 | 5.4 | movimiento | 8 | 1.37 | apetitivo | 1 | 2.5 | +0.01 |
| ctx.dlpfc | 9592 | 570172 | 5.8 | movimiento | 9 | 1.58 | apetitivo | 1 | 2.8 | +0.00 |
| ctx.dmpfc | 4798 | 207667 | 5.6 | movimiento | 8 | 1.76 | apetitivo | 1 | 2.7 | +0.03 |
| ctx.entorhinal | 1278 | 78011 | 5.8 | movimiento | 9 | 1.80 | apetitivo | 1 | 2.4 | +0.02 |
| ctx.fef | 1600 | 67036 | 5.4 | movimiento | 9 | 1.50 | apetitivo | 1 | 2.4 | +0.02 |
| ctx.frontopolar | 3998 | 164448 | 5.7 | movimiento | 8 | 1.56 | apetitivo | 1 | 3.0 | -0.00 |
| ctx.fusiform | 4798 | 217793 | 5.8 | movimiento | 9 | 1.68 | apetitivo | 1 | 2.3 | +0.03 |
| ctx.insula_ant | 1920 | 112453 | 5.1 | movimiento | 9 | 1.40 | apetitivo | 1 | 2.3 | +0.03 |
| ctx.insula_post | 1920 | 73607 | 8.2 | movimiento | 9 | 1.13 | apetitivo | 0 | 1.5 | +0.05 |
| ctx.itg | 6398 | 277608 | 6.0 | movimiento | 9 | 1.39 | apetitivo | 1 | 2.4 | +0.03 |
| ctx.m1 | 3998 | 199169 | 5.9 | movimiento | 9 | 3.19 | apetitivo | 5 | 5.1 | +0.01 |
| ctx.mtg | 7196 | 332288 | 6.0 | movimiento | 9 | 1.73 | apetitivo | 1 | 2.9 | +0.00 |
| ctx.ofc | 5598 | 336966 | 6.3 | movimiento | 9 | 1.91 | apetitivo | 2 | 3.4 | -0.02 |
| ctx.operculum | 2400 | 99922 | 6.3 | movimiento | 8 | 1.31 | apetitivo | 1 | 2.1 | +0.00 |
| ctx.parahippocampal | 2400 | 113344 | 6.1 | movimiento | 9 | 1.46 | apetitivo | 1 | 2.4 | +0.02 |
| ctx.pcc | 3200 | 161129 | 6.0 | movimiento | 9 | 1.23 | apetitivo | 1 | 2.3 | +0.01 |
| ctx.precuneus | 4798 | 213081 | 5.1 | movimiento | 6 | 1.35 | apetitivo | 1 | 2.3 | +0.04 |
| ctx.premotor | 4798 | 304579 | 5.7 | movimiento | 9 | 1.40 | apetitivo | 1 | 2.1 | +0.00 |
| ctx.retrosplenial | 1600 | 68079 | 5.7 | movimiento | 7 | 1.27 | apetitivo | 1 | 2.1 | +0.02 |
| ctx.s1 | 4796 | 211812 | 7.6 | movimiento | 10 | 1.19 | apetitivo | 0 | 1.7 | +0.02 |
| ctx.sma | 2400 | 127857 | 6.0 | movimiento | 9 | 1.37 | apetitivo | 0 | 1.8 | -0.01 |
| ctx.smg | 4798 | 228973 | 5.7 | movimiento | 8 | 1.34 | apetitivo | 1 | 2.4 | +0.00 |
| ctx.spl | 6398 | 359515 | 5.7 | movimiento | 9 | 1.54 | apetitivo | 2 | 3.0 | +0.01 |
| ctx.stg | 4798 | 227499 | 5.9 | movimiento | 10 | 1.50 | apetitivo | 1 | 2.8 | +0.02 |
| ctx.temporal_pole | 3200 | 164497 | 6.5 | movimiento | 9 | 1.53 | apetitivo | 2 | 3.1 | +0.01 |
| ctx.v1 | 7196 | 267433 | 4.9 | movimiento | 7 | 1.11 | apetitivo | 0 | 1.8 | +0.03 |
| ctx.v2v3 | 7994 | 363897 | 6.0 | movimiento | 9 | 1.30 | apetitivo | 1 | 2.0 | +0.03 |
| ctx.v4 | 3200 | 136285 | 6.0 | movimiento | 9 | 1.49 | apetitivo | 1 | 2.9 | +0.02 |
| ctx.v5mt | 1276 | 50013 | 5.5 | movimiento | 6 | 1.38 | apetitivo | 1 | 2.2 | +0.01 |
| ctx.visual_assoc | 6398 | 285989 | 5.7 | movimiento | 9 | 1.40 | apetitivo | 1 | 2.4 | +0.03 |
| ctx.vlpfc | 3200 | 150389 | 6.0 | movimiento | 9 | 1.60 | apetitivo | 1 | 2.6 | +0.01 |
| ctx.vmpfc | 3998 | 212942 | 6.1 | movimiento | 8 | 1.91 | apetitivo | 3 | 3.4 | +0.02 |
| ctx.wernicke | 2400 | 121494 | 5.0 | movimiento | 8 | 1.63 | apetitivo | 1 | 2.8 | +0.05 |
| epi.habenula | 40 | 72 | 4.2 | social | 12 | 456.25 | olfato_gusto | 11 | 5474.8 | +0.00 |
| gb.accumbens | 322 | 22038 | 1.1 | movimiento | 0 | 9.68 | apetitivo | 7 | 22.0 | +0.54 |
| gb.caudate | 600 | 29597 | 0.7 | movimiento | 0 | 10.11 | apetitivo | 8 | 43.9 | +0.52 |
| gb.gpe | 100 | 0 | 0.9 | visual | 0 | - | - | - | - | - |
| gb.gpi | 50 | 0 | 0.9 | episodica | 0 | - | - | - | - | - |
| gb.putamen | 800 | 44585 | 0.6 | olfato_gusto | 0 | 8.76 | apetitivo | 7 | 33.0 | +0.34 |
| gb.snc | 50 | 0 | 3.0 | visual | 4 | - | - | - | - | - |
| gb.snr | 70 | 0 | 1.3 | episodica | 0 | - | - | - | - | - |
| gb.stn | 50 | 665 | 2.1 | movimiento | 1 | 259.57 | apetitivo | 11 | 4683.2 | -0.21 |
| gb.vp | 50 | 0 | 2.0 | movimiento | 1 | - | - | - | - | - |
| gb.vta | 60 | 266 | 2.7 | episodica | 6 | 766.92 | movimiento | 11 | 3678.8 | +0.24 |
| hip.ca1 | 380 | 13001 | 2.2 | olfato_gusto | 2 | 1.44 | apetitivo | 1 | 0.8 | -0.02 |
| hip.ca3 | 250 | 6813 | 2.3 | olfato_gusto | 2 | 1.23 | apetitivo | 0 | 1.9 | -0.11 |
| hip.dg | 520 | 5175 | 1.6 | olfato_gusto | 1 | 1.29 | espacial | 0 | 1.9 | -0.10 |
| hip.sub | 130 | 2339 | 2.0 | olfato_gusto | 1 | 4.26 | apetitivo | 7 | 28.7 | +0.16 |
| hpt.arc | 32 | 0 | 9.5 | movimiento | 11 | - | - | - | - | - |
| hpt.dmh | 24 | 0 | 4.8 | social | 7 | - | - | - | - | - |
| hpt.lh | 76 | 197 | 16.9 | episodica | 8 | 303.94 | olfato_gusto | 11 | 1757.4 | +0.43 |
| hpt.mamilar | 60 | 0 | 1.5 | olfato_gusto | 1 | - | - | - | - | - |
| hpt.mnpo | 16 | 0 | 59.7 | episodica | 10 | - | - | - | - | - |
| hpt.mpo | 48 | 96 | 4.6 | tacto | 7 | 452.39 | apetitivo | 10 | 5.0 | +0.84 |
| hpt.pvn | 16 | 64 | 1.2 | movimiento | 0 | 397.44 | episodica | 1 | 860.5 | +0.00 |
| hpt.scn | 16 | 0 | 1.2 | episodica | 0 | - | - | - | - | - |
| hpt.tmn | 20 | 0 | 33.7 | episodica | 10 | - | - | - | - | - |
| hpt.vlpo | 16 | 0 | 11.9 | social | 7 | - | - | - | - | - |
| hpt.vmh | 30 | 295 | 25.3 | movimiento | 3 | 2.62 | olfato_gusto | 5 | 2.1 | +0.11 |
| med.asta | 120 | 0 | 2.3 | episodica | 2 | - | - | - | - | - |
| med.ia | 120 | 0 | 6.3 | movimiento | 3 | - | - | - | - | - |
| med.premotora | 200 | 0 | 5.4 | movimiento | 3 | - | - | - | - | - |
| mes.ci | 140 | 405 | 0.5 | apetitivo | 0 | 1.62 | musica | 2 | 1.3 | -0.09 |
| mes.cs | 200 | 1356 | 2.9 | trabajo | 2 | 1.01 | episodica | 3 | 2.8 | -0.07 |
| mes.frm | 80 | 0 | 0.6 | episodica | 0 | - | - | - | - | - |
| mes.ipn | 8 | 0 | 0.7 | social | 0 | - | - | - | - | - |
| mes.pag | 80 | 236 | 1.2 | movimiento | 0 | 53.37 | trabajo | 1 | 51.7 | +0.00 |
| mes.ppn | 56 | 94 | 20.1 | episodica | 7 | 806.65 | olfato_gusto | 11 | 4640.1 | -1.00 |
| mes.pretecto | 24 | 72 | 1.1 | olfato_gusto | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| mes.rafe_dorsal | 24 | 186 | 21.9 | episodica | 10 | 152.73 | movimiento | 3 | 304.8 | -0.11 |
| mes.rafe_mediano | 12 | 0 | 19.7 | episodica | 11 | - | - | - | - | - |
| mes.rmtg | 16 | 0 | 4.6 | olfato_gusto | 12 | - | - | - | - | - |
| mes.rojo | 180 | 461 | 4.4 | movimiento | 2 | 32.53 | tacto | 1 | 39.1 | +0.00 |
| olf.bulbo | 224 | 2209 | 4.8 | movimiento | 3 | 1.53 | tacto | 2 | 1.2 | +0.00 |
| olf.piriforme | 400 | 9803 | 3.9 | movimiento | 6 | 1.55 | apetitivo | 4 | 2.5 | +0.39 |
| pon.coclear | 80 | 0 | 0.8 | apetitivo | 0 | - | - | - | - | - |
| pon.frp | 80 | 553 | 0.5 | movimiento | 0 | 91.99 | tacto | 7 | 202.6 | -0.09 |
| pon.frpp | 36 | 93 | 0.4 | parpadeo | 0 | 35.65 | visual | 5 | 8.6 | +0.00 |
| pon.lc | 20 | 89 | 3.1 | tacto | 9 | 0.00 | musica | 0 | 0.0 | +0.00 |
| pon.np | 820 | 9756 | 0.8 | movimiento | 0 | 1.80 | movimiento | 7 | 1.7 | +0.04 |
| pon.oliva_sup | 40 | 0 | 0.3 | espacial | 0 | - | - | - | - | - |
| pon.omnipausa | 6 | 0 | 0.4 | musica | 0 | - | - | - | - | - |
| pon.pb | 50 | 99 | 0.9 | visual | 0 | 0.00 | movimiento | 3 | 751.8 | +0.00 |
| pon.trigemino | 60 | 0 | 1.8 | movimiento | 1 | - | - | - | - | - |
| pon.vestibular | 80 | 0 | 0.6 | episodica | 0 | - | - | - | - | - |
| prb.bnst | 40 | 479 | 0.6 | episodica | 0 | 2.73 | apetitivo | 7 | 21.3 | -0.14 |
| prb.ch4 | 70 | 390 | 18.7 | episodica | 8 | 2.23 | parpadeo | 2 | 1.4 | +0.00 |
| prb.septum | 88 | 555 | 1.7 | olfato_gusto | 1 | 10.30 | apetitivo | 9 | 55.6 | +0.00 |
| sal.auto | 76 | 0 | 1.0 | tacto | 0 | - | - | - | - | - |
| sal.cuello | 12 | 96 | 1.6 | movimiento | 1 | 479.64 | miedo | 5 | 1360.0 | +0.00 |
| sal.endo | 73 | 0 | 15.0 | movimiento | 10 | - | - | - | - | - |
| sal.facial | 24 | 245 | 1.0 | movimiento | 0 | 2.43 | espacial | 3 | 3.2 | +0.03 |
| sal.faringe | 16 | 191 | 4.4 | olfato_gusto | 2 | 3.19 | apetitivo | 8 | 5.1 | +0.63 |
| sal.lengua | 16 | 160 | 1.7 | movimiento | 1 | 1.48 | social | 2 | 1.1 | +0.10 |
| sal.masticacion | 16 | 192 | 1.6 | movimiento | 1 | 1.15 | social | 0 | 1.7 | +0.00 |
| sal.medular | 160 | 1710 | 8.0 | movimiento | 7 | 2.39 | movimiento | 8 | 5.8 | +0.06 |
| sal.ocular | 36 | 0 | 2.9 | movimiento | 8 | - | - | - | - | - |
| sal.respiracion | 8 | 0 | 2.6 | social | 8 | - | - | - | - | - |
| tal.an | 100 | 1653 | 180.3 | episodica | 12 | 5.02 | apetitivo | 12 | 22.4 | +0.12 |
| tal.il | 100 | 0 | 10.6 | movimiento | 11 | - | - | - | - | - |
| tal.lgn | 240 | 2775 | 7.8 | episodica | 11 | 1.19 | visual | 0 | 1.1 | -0.05 |
| tal.lm | 60 | 1298 | 358.4 | episodica | 12 | 2.35 | social | 7 | 1.5 | +0.22 |
| tal.lp | 120 | 2117 | 235.5 | episodica | 12 | 66.78 | apetitivo | 10 | 1.3 | -0.11 |
| tal.md | 220 | 5625 | 5.2 | movimiento | 10 | 6.42 | apetitivo | 8 | 16.9 | +0.03 |
| tal.mgn | 140 | 1624 | 103.3 | episodica | 12 | 1.20 | apetitivo | 2 | 2.7 | -0.03 |
| tal.pulvinar | 280 | 4893 | 258.2 | episodica | 12 | 1.87 | trabajo | 6 | 0.8 | -0.03 |
| tal.trn | 240 | 2993 | 12.1 | episodica | 12 | 1.54 | movimiento | 2 | 1.5 | -0.11 |
| tal.va | 140 | 1662 | 4.5 | movimiento | 10 | 7.67 | apetitivo | 7 | 6.3 | +0.00 |
| tal.vl | 200 | 2308 | 7.4 | movimiento | 11 | 3.01 | apetitivo | 8 | 7.3 | +0.09 |
| tal.vpl | 180 | 2095 | 71.2 | episodica | 11 | 1.26 | tacto | 0 | 0.8 | -0.06 |
| tal.vpm | 90 | 1051 | 75.0 | episodica | 12 | 1.69 | sueno | 4 | 5.4 | -0.01 |
| tal.vpmpc | 30 | 348 | 148.0 | episodica | 12 | 218.17 | olfato_gusto | 10 | 1.4 | +0.41 |

## Señaladas

**Se activan y sus sinapsis cambian (entre paréntesis, en cuántos bloques)** · 59: amg.bla (6), amg.cel (11), amg.itc (10), cbl.X (11), cbl.zonas (11), ctx.acc (1), ctx.angular (1), ctx.broca (1), ctx.dlpfc (1), ctx.dmpfc (1), ctx.entorhinal (1), ctx.fef (1), ctx.frontopolar (1), ctx.fusiform (1), ctx.insula_ant (1), ctx.itg (1), ctx.m1 (5), ctx.mtg (1), ctx.ofc (2), ctx.operculum (1), ctx.parahippocampal (1), ctx.pcc (1), ctx.precuneus (1), ctx.premotor (1), ctx.retrosplenial (1), ctx.smg (1), ctx.spl (2), ctx.stg (1), ctx.temporal_pole (2), ctx.v2v3 (1), ctx.v4 (1), ctx.v5mt (1), ctx.visual_assoc (1), ctx.vlpfc (1), ctx.vmpfc (3), ctx.wernicke (1), gb.stn (11), gb.vta (11), hip.ca1 (1), hip.sub (7), hpt.vmh (5), mes.cs (3), mes.rojo (1), olf.bulbo (2), olf.piriforme (4), prb.ch4 (2), prb.septum (9), sal.medular (8), tal.an (12), tal.lm (7), tal.lp (10), tal.md (8), tal.mgn (2), tal.pulvinar (6), tal.trn (2), tal.va (7), tal.vl (8), tal.vpm (4), tal.vpmpc (10)

**Sus sinapsis cambian sin que cambie el reparto de su actividad** · 20: amg.come (5), cbl.IX (11), cbl.VI (11), cbl.VIIB (11), cbl.VIII (11), cbl.ant (11), cbl.crusI (11), cbl.crusII (11), cbl.verm_ant (11), cbl.verm_post (11), cla.claustro (6), gb.accumbens (7), gb.caudate (8), gb.putamen (7), mes.ci (2), mes.pag (1), pon.frp (7), pon.np (7), prb.bnst (7), sal.facial (3)

**Se activan y sus sinapsis no cambian más que en reposo** · 9: ctx.a1 (act ×6.7 en movimiento, sin ×1.31), ctx.insula_post (act ×8.2 en movimiento, sin ×1.13), ctx.s1 (act ×7.6 en movimiento, sin ×1.19), ctx.sma (act ×6.0 en movimiento, sin ×1.37), ctx.v1 (act ×4.9 en movimiento, sin ×1.11), hip.ca3 (act ×2.3 en olfato_gusto, sin ×1.23), hip.dg (act ×1.6 en olfato_gusto, sin ×1.29), tal.lgn (act ×7.8 en episodica, sin ×1.19), tal.vpl (act ×71.2 en episodica, sin ×1.26)

**Ni se activan ni cambian con ningún bloque** · 2: amg.cem (act ×1.2, sin ×0.86), bul.frb (act ×0.8, sin ×0.14)

**Se activan y no tienen ninguna sinapsis plástica de entrada** · 29: bul.cuneiforme (act ×3.3 en tacto), bul.deglucion (act ×13.2 en olfato_gusto), bul.gracil (act ×7.3 en movimiento), bul.oliva (act ×43.2 en movimiento), bul.prebotzinger (act ×6.1 en episodica), bul.rafe_magno (act ×27.1 en espacial), bul.rafe_palido (act ×4.2 en tacto), bul.rvlm (act ×3.1 en social), cbl.dentado (act ×1.6 en olfato_gusto), cbl.fastigio (act ×1.9 en episodica), cbl.interpuesto (act ×1.6 en episodica), gb.snc (act ×3.0 en visual), gb.vp (act ×2.0 en movimiento), hpt.arc (act ×9.5 en movimiento), hpt.dmh (act ×4.8 en social), hpt.mamilar (act ×1.5 en olfato_gusto), hpt.mnpo (act ×59.7 en episodica), hpt.tmn (act ×33.7 en episodica), hpt.vlpo (act ×11.9 en social), med.asta (act ×2.3 en episodica), med.ia (act ×6.3 en movimiento), med.premotora (act ×5.4 en movimiento), mes.rafe_mediano (act ×19.7 en episodica), mes.rmtg (act ×4.6 en olfato_gusto), pon.trigemino (act ×1.8 en movimiento), sal.endo (act ×15.0 en movimiento), sal.ocular (act ×2.9 en movimiento), sal.respiracion (act ×2.6 en social), tal.il (act ×10.6 en movimiento)

**Sin sinapsis plásticas de entrada y sin activarse** · 14: bul.cvlm, bul.lrn, bul.trigemino, gb.gpe, gb.gpi, gb.snr, hpt.scn, mes.frm, mes.ipn, pon.coclear, pon.oliva_sup, pon.omnipausa, pon.vestibular, sal.auto

**Con menos de 200 sinapsis plásticas a esta escala (no se juzgan)** · 15: bul.nts, epi.habenula, hpt.lh, hpt.mpo, hpt.pvn, mes.ppn, mes.pretecto, mes.rafe_dorsal, pon.frpp, pon.lc, pon.pb, sal.cuello, sal.faringe, sal.lengua, sal.masticacion

**Consigna de la corteza motora** (cambio medio, en octavas, por bloque): reposo 0.0000, reposo_b 0.0000, musica 0.0000, apetitivo 0.0001, miedo 0.0000, parpadeo 0.0000, visual 0.0001, tacto 0.0001, movimiento 0.0001, episodica 0.0000, espacial 0.0000, trabajo 0.0001, olfato_gusto 0.0002, social 0.0000, sueno 0.0000, reposo2 0.0000

