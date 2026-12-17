# Batería de aprendizaje general · p42_r4_puerta

Plantilla `estudios\aprendizaje\datos\estado_p40_r4_e0.1`, escala 0.1, ensayo de la guía `ib=0.3,zonas=1,nr=0.05,pfw=0.1,sal=0.6,pcn=0.5,nuc=5,cfw=0.1,col=0.15,auds=0.02,trig=0.15,pb=0.15`.  Bloques de 120 s; todo entra por los sentidos del cuerpo.

- **act**: cuánto cambia el reparto de la actividad entre las neuronas de la región respecto del primer reposo, dividido entre lo que cambia de un reposo al siguiente (1 = como el azar).
- **sin**: dispersión, entre las neuronas de la región, del cambio medio de sus sinapsis plásticas excitadoras de entrada, dividida entre la del reposo (1 = como sin hacer nada).  Si unas neuronas aprenden y otras no, sube.
- **neto**: cambio medio con signo de cada vía que llega a la región, entre el del reposo.
- **r**: correlación, entre neuronas, de cuánto se activó cada una con cuánto cambiaron sus entradas.

## Por bloque

| Bloque | Regiones más activadas (act) | Regiones cuyas sinapsis más cambian (sin; n = neto) |
|---|---|---|
| tono que anuncia dulce | hpt.mnpo ×4.5, bul.deglucion ×4.3, tal.lm ×3.9, tal.pulvinar ×3.8, tal.lp ×3.3, bul.rafe_magno ×3.2, tal.an ×3.1, tal.trn ×3.0, tal.vpmpc ×2.8, bul.prebotzinger ×2.8 | tal.lp ×30.3, gb.putamen ×5.1 (n ×15), gb.caudate ×3.6 (n ×13), mes.ci ×2.7, gb.accumbens ×2.5 (n ×4), mes.cs ×1.6 (n ×4), tal.vl ×1.8, gb.vta ×1.7 (n ×3), hpt.vmh ×1.7 (n ×2), tal.pulvinar ×1.6 |
| rejillas, una premiada | tal.lm ×5.3, tal.pulvinar ×4.9, tal.lp ×4.3, bul.rafe_magno ×4.1, bul.prebotzinger ×4.1, tal.lgn ×3.6, tal.an ×3.5, tal.vpmpc ×3.5, tal.trn ×3.4, tal.vpm ×2.9 | tal.lp ×14.1, mes.rojo ×0.0 (n ×17), sal.facial ×6.2 (n ×6), gb.caudate ×2.8 (n ×9), gb.putamen ×3.5 (n ×8), gb.accumbens ×2.1 (n ×3), hpt.vmh ×1.7, tal.vpmpc ×1.7, sal.medular ×1.6, gb.vta ×1.5 (n ×3) |
| vibración, presión y caricia | bul.prebotzinger ×7.7, tal.lm ×7.3, tal.pulvinar ×6.7, tal.lp ×5.5, tal.vpmpc ×4.8, bul.cuneiforme ×4.2, tal.vpm ×4.1, tal.an ×4.1, tal.trn ×3.9, cbl.zonas ×3.3 | tal.lp ×14.5, gb.putamen ×2.9 (n ×7), gb.caudate ×2.5 (n ×7), tal.lm ×2.3, hpt.vmh ×2.1 (n ×2), gb.vta ×1.8 (n ×4), gb.accumbens ×2.1 (n ×3), tal.vl ×1.9, tal.pulvinar ×1.9, mes.ci ×1.8 |
| olores, sabores y malestar | tal.lm ×132.4, tal.pulvinar ×116.4, tal.lp ×104.7, tal.an ×60.8, tal.vpmpc ×36.3, tal.vpm ×21.6, tal.vpl ×17.8, tal.il ×14.4, bul.deglucion ×14.3, tal.mgn ×11.9 | gb.caudate ×2.7 (n ×8), gb.putamen ×3.2 (n ×7), amg.cel ×3.3 (n ×3), gb.accumbens ×2.7 (n ×4), gb.vta ×2.1 (n ×5), sal.facial ×2.6 (n ×3), amg.itc ×1.8 (n ×5), hpt.vmh ×1.5 (n ×4), cla.claustro ×1.9, pon.np ×1.8 |
| movimiento guiado por el maestro (andar y comer) | tal.lm ×407.8, tal.pulvinar ×294.5, tal.lp ×277.9, tal.an ×173.1, tal.vpmpc ×112.4, tal.vpm ×60.5, tal.vpl ×54.6, tal.mgn ×49.9, bul.oliva ×49.3, mes.ppn ×33.0 | tal.lp ×43.5, tal.lm ×3.5, gb.caudate ×1.9 (n ×5), gb.putamen ×2.2 (n ×3), cbl.zonas ×2.0 (n ×2), amg.itc ×1.5 (n ×4), amg.come ×2.0, amg.cel ×1.9, tal.an ×1.6, gb.accumbens ×1.5 (n ×3) |
| emparejamiento diferido | tal.lm ×104.7, tal.an ×92.1, hpt.mnpo ×79.6, tal.pulvinar ×70.0, tal.lp ×68.1, hpt.tmn ×50.5, tal.vpmpc ×50.2, mes.ppn ×37.8, tal.mgn ×34.9, prb.ch4 ×31.4 | mes.rojo ×31.9 (n ×39), sal.facial ×21.9 (n ×11), tal.lp ×8.6, tal.vpmpc ×3.3, tal.lm ×2.5, gb.putamen ×2.5 (n ×4), gb.caudate ×2.2 (n ×4), gb.accumbens ×2.0 (n ×3), olf.bulbo ×1.1 (n ×4), tal.pulvinar ×1.8 |

## Por región

| Región | Neuronas | Sinapsis plásticas exc. | Mayor act (×) | En | Bloques activada | Mayor sin (×) | En | Bloques con cambio | Mayor neto (×) | r en su bloque más activo |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---:|
| amg.bla | 300 | 18671 | 3.1 | olfato_gusto | 2 | 1.19 | apetitivo | 0 | 1.6 | -0.24 |
| amg.cel | 40 | 236 | 1.2 | trabajo | 0 | 3.31 | olfato_gusto | 3 | 3.4 | +0.07 |
| amg.cem | 40 | 310 | 0.8 | movimiento | 0 | 0.87 | apetitivo | 0 | 0.7 | +0.19 |
| amg.come | 60 | 594 | 0.3 | olfato_gusto | 0 | 2.00 | movimiento | 2 | 1.8 | +0.07 |
| amg.itc | 20 | 239 | 1.3 | olfato_gusto | 0 | 1.75 | olfato_gusto | 3 | 4.8 | +0.18 |
| bul.cuneiforme | 50 | 0 | 4.2 | tacto | 3 | - | - | - | - | - |
| bul.cvlm | 12 | 0 | 0.5 | trabajo | 0 | - | - | - | - | - |
| bul.deglucion | 32 | 0 | 14.3 | olfato_gusto | 5 | - | - | - | - | - |
| bul.frb | 80 | 549 | 1.2 | movimiento | 0 | 0.20 | tacto | 0 | 0.5 | +0.34 |
| bul.gracil | 40 | 0 | 8.3 | movimiento | 2 | - | - | - | - | - |
| bul.lrn | 50 | 0 | 1.9 | olfato_gusto | 1 | - | - | - | - | - |
| bul.nts | 80 | 98 | 7.9 | movimiento | 6 | 0.28 | tacto | 0 | 0.9 | -1.00 |
| bul.oliva | 180 | 0 | 49.3 | movimiento | 2 | - | - | - | - | - |
| bul.prebotzinger | 16 | 0 | 8.3 | movimiento | 6 | - | - | - | - | - |
| bul.rafe_magno | 16 | 0 | 9.0 | trabajo | 6 | - | - | - | - | - |
| bul.rafe_palido | 16 | 0 | 2.9 | olfato_gusto | 5 | - | - | - | - | - |
| bul.rvlm | 16 | 0 | 3.7 | trabajo | 6 | - | - | - | - | - |
| bul.trigemino | 50 | 0 | 1.1 | tacto | 0 | - | - | - | - | - |
| cbl.IX | 38352 | 113964 | 0.5 | olfato_gusto | 0 | 0.52 | movimiento | 0 | 1.1 | -0.27 |
| cbl.VI | 63924 | 192000 | 0.6 | olfato_gusto | 0 | 0.64 | apetitivo | 0 | 0.3 | +0.01 |
| cbl.VIIB | 44746 | 131981 | 0.6 | movimiento | 0 | 0.73 | trabajo | 0 | 0.5 | +0.23 |
| cbl.VIII | 57532 | 174000 | 0.7 | movimiento | 0 | 0.85 | movimiento | 0 | 0.2 | +0.00 |
| cbl.X | 25570 | 78000 | 1.2 | movimiento | 0 | 0.45 | olfato_gusto | 0 | 0.3 | +0.21 |
| cbl.ant | 63924 | 192000 | 0.6 | olfato_gusto | 0 | 0.60 | olfato_gusto | 0 | 1.7 | +0.05 |
| cbl.crusI | 121456 | 366000 | 0.5 | olfato_gusto | 0 | 0.83 | movimiento | 0 | 0.8 | -0.17 |
| cbl.crusII | 108668 | 323899 | 0.6 | movimiento | 0 | 0.73 | olfato_gusto | 0 | 0.8 | +0.02 |
| cbl.dentado | 120 | 0 | 2.0 | trabajo | 2 | - | - | - | - | - |
| cbl.fastigio | 42 | 0 | 1.8 | trabajo | 1 | - | - | - | - | - |
| cbl.interpuesto | 52 | 0 | 1.8 | trabajo | 4 | - | - | - | - | - |
| cbl.verm_ant | 51140 | 156000 | 1.4 | olfato_gusto | 0 | 0.65 | visual | 0 | 0.4 | -0.18 |
| cbl.verm_post | 63924 | 192000 | 1.0 | movimiento | 0 | 0.37 | olfato_gusto | 0 | 0.4 | +0.10 |
| cbl.zonas | 560 | 799989 | 13.8 | movimiento | 6 | 2.02 | movimiento | 1 | 2.4 | +0.79 |
| cla.claustro | 80 | 1721 | 0.5 | olfato_gusto | 0 | 1.94 | olfato_gusto | 1 | 0.4 | +0.11 |
| ctx.a1 | 1278 | 46815 | 9.0 | movimiento | 5 | 0.96 | visual | 0 | 1.3 | +0.01 |
| ctx.acc | 3998 | 264946 | 9.8 | movimiento | 5 | 0.97 | tacto | 0 | 0.7 | +0.00 |
| ctx.angular | 4798 | 244749 | 8.3 | movimiento | 5 | 1.02 | tacto | 0 | 0.8 | +0.01 |
| ctx.broca | 3200 | 170670 | 9.1 | movimiento | 5 | 1.04 | visual | 0 | 0.8 | +0.01 |
| ctx.dlpfc | 9592 | 570331 | 9.0 | movimiento | 5 | 1.05 | apetitivo | 0 | 0.9 | +0.02 |
| ctx.dmpfc | 4798 | 207768 | 8.0 | movimiento | 5 | 1.16 | tacto | 0 | 1.0 | +0.02 |
| ctx.entorhinal | 1278 | 78023 | 9.5 | movimiento | 5 | 1.02 | tacto | 0 | 0.5 | +0.02 |
| ctx.fef | 1600 | 67064 | 8.3 | movimiento | 5 | 1.17 | apetitivo | 0 | 0.7 | -0.02 |
| ctx.frontopolar | 3998 | 164483 | 9.7 | movimiento | 5 | 1.03 | olfato_gusto | 0 | 0.7 | +0.00 |
| ctx.fusiform | 4798 | 217801 | 9.0 | movimiento | 5 | 0.97 | apetitivo | 0 | 0.6 | +0.02 |
| ctx.insula_ant | 1920 | 112450 | 7.9 | movimiento | 5 | 1.07 | tacto | 0 | 0.8 | -0.01 |
| ctx.insula_post | 1920 | 73627 | 9.5 | olfato_gusto | 5 | 1.00 | visual | 0 | 1.1 | +0.05 |
| ctx.itg | 6398 | 277531 | 9.3 | movimiento | 5 | 1.00 | visual | 0 | 0.7 | -0.00 |
| ctx.m1 | 3998 | 198963 | 9.1 | movimiento | 5 | 0.77 | apetitivo | 0 | 0.6 | -0.00 |
| ctx.mtg | 7196 | 332329 | 10.5 | movimiento | 5 | 0.98 | visual | 0 | 0.6 | +0.01 |
| ctx.ofc | 5598 | 337074 | 9.6 | movimiento | 5 | 1.00 | visual | 0 | 0.9 | +0.01 |
| ctx.operculum | 2400 | 99901 | 9.0 | movimiento | 5 | 1.08 | olfato_gusto | 0 | 0.9 | -0.02 |
| ctx.parahippocampal | 2400 | 113346 | 10.0 | movimiento | 5 | 1.03 | apetitivo | 0 | 0.6 | +0.00 |
| ctx.pcc | 3200 | 161153 | 8.9 | movimiento | 5 | 1.01 | visual | 0 | 0.8 | -0.02 |
| ctx.precuneus | 4798 | 213052 | 5.5 | movimiento | 5 | 1.00 | olfato_gusto | 0 | 0.7 | -0.00 |
| ctx.premotor | 4798 | 304650 | 8.8 | movimiento | 5 | 1.06 | tacto | 0 | 0.8 | +0.01 |
| ctx.retrosplenial | 1600 | 68087 | 8.0 | movimiento | 5 | 0.92 | apetitivo | 0 | 0.8 | +0.00 |
| ctx.s1 | 4796 | 211896 | 9.1 | olfato_gusto | 5 | 1.08 | apetitivo | 0 | 0.8 | +0.03 |
| ctx.sma | 2400 | 127892 | 11.0 | movimiento | 5 | 0.96 | apetitivo | 0 | 0.7 | -0.02 |
| ctx.smg | 4798 | 229029 | 6.3 | movimiento | 5 | 1.03 | visual | 0 | 0.9 | +0.02 |
| ctx.spl | 6398 | 359462 | 7.3 | movimiento | 5 | 0.95 | tacto | 0 | 0.7 | +0.01 |
| ctx.stg | 4798 | 227509 | 8.4 | movimiento | 5 | 1.04 | apetitivo | 0 | 0.6 | +0.01 |
| ctx.temporal_pole | 3200 | 164524 | 9.7 | movimiento | 5 | 1.08 | tacto | 0 | 0.7 | +0.02 |
| ctx.v1 | 7196 | 267420 | 6.8 | movimiento | 5 | 1.01 | tacto | 0 | 0.9 | +0.00 |
| ctx.v2v3 | 7994 | 363879 | 8.2 | movimiento | 5 | 1.02 | visual | 0 | 0.7 | +0.01 |
| ctx.v4 | 3200 | 136302 | 8.4 | movimiento | 5 | 1.10 | visual | 0 | 0.6 | -0.01 |
| ctx.v5mt | 1276 | 50055 | 5.6 | movimiento | 5 | 0.92 | visual | 0 | 1.0 | -0.00 |
| ctx.visual_assoc | 6398 | 286047 | 8.1 | movimiento | 5 | 1.00 | visual | 0 | 0.6 | +0.00 |
| ctx.vlpfc | 3200 | 150431 | 9.8 | movimiento | 5 | 1.20 | tacto | 0 | 1.1 | +0.01 |
| ctx.vmpfc | 3998 | 212983 | 9.0 | movimiento | 5 | 0.96 | apetitivo | 0 | 1.0 | -0.01 |
| ctx.wernicke | 2400 | 121550 | 9.2 | movimiento | 5 | 1.10 | tacto | 0 | 0.6 | +0.00 |
| epi.habenula | 40 | 71 | 4.3 | movimiento | 6 | 1.72 | apetitivo | 4 | 3.3 | +0.00 |
| gb.accumbens | 322 | 22049 | 1.0 | movimiento | 0 | 2.73 | olfato_gusto | 6 | 4.4 | +0.27 |
| gb.caudate | 600 | 29660 | 0.6 | movimiento | 0 | 3.64 | apetitivo | 6 | 12.9 | +0.39 |
| gb.gpe | 100 | 0 | 1.2 | movimiento | 0 | - | - | - | - | - |
| gb.gpi | 50 | 0 | 0.8 | trabajo | 0 | - | - | - | - | - |
| gb.putamen | 800 | 44636 | 0.6 | movimiento | 0 | 5.06 | apetitivo | 6 | 15.1 | +0.31 |
| gb.snc | 50 | 0 | 3.8 | movimiento | 5 | - | - | - | - | - |
| gb.snr | 70 | 0 | 1.0 | trabajo | 0 | - | - | - | - | - |
| gb.stn | 50 | 667 | 2.0 | movimiento | 2 | 1.58 | tacto | 1 | 1.8 | +0.23 |
| gb.vp | 50 | 0 | 1.9 | movimiento | 1 | - | - | - | - | - |
| gb.vta | 60 | 265 | 6.3 | movimiento | 4 | 2.11 | olfato_gusto | 4 | 5.2 | +0.51 |
| hip.ca1 | 380 | 13008 | 1.9 | olfato_gusto | 1 | 0.71 | movimiento | 0 | 0.9 | +0.20 |
| hip.ca3 | 250 | 6811 | 1.8 | olfato_gusto | 1 | 1.03 | olfato_gusto | 0 | 0.8 | +0.08 |
| hip.dg | 520 | 5177 | 1.3 | olfato_gusto | 0 | 1.13 | tacto | 0 | 0.2 | +0.07 |
| hip.sub | 130 | 2334 | 1.9 | olfato_gusto | 1 | 1.13 | movimiento | 0 | 0.4 | +0.16 |
| hpt.arc | 32 | 0 | 9.5 | movimiento | 6 | - | - | - | - | - |
| hpt.dmh | 24 | 0 | 3.0 | olfato_gusto | 5 | - | - | - | - | - |
| hpt.lh | 76 | 195 | 18.9 | trabajo | 5 | 6.19 | olfato_gusto | 6 | 8.5 | -0.35 |
| hpt.mamilar | 60 | 0 | 2.1 | olfato_gusto | 1 | - | - | - | - | - |
| hpt.mnpo | 16 | 0 | 79.6 | trabajo | 6 | - | - | - | - | - |
| hpt.mpo | 48 | 94 | 3.9 | movimiento | 5 | 3.60 | tacto | 5 | 1.3 | +0.28 |
| hpt.pvn | 16 | 63 | 0.9 | trabajo | 0 | 0.00 | apetitivo | 0 | 0.0 | +0.00 |
| hpt.scn | 16 | 0 | 1.2 | tacto | 0 | - | - | - | - | - |
| hpt.tmn | 20 | 0 | 50.5 | trabajo | 5 | - | - | - | - | - |
| hpt.vlpo | 16 | 0 | 9.7 | trabajo | 4 | - | - | - | - | - |
| hpt.vmh | 30 | 295 | 22.8 | movimiento | 1 | 2.06 | olfato_gusto | 4 | 4.1 | +0.10 |
| med.asta | 120 | 0 | 1.6 | trabajo | 1 | - | - | - | - | - |
| med.ia | 120 | 0 | 18.5 | movimiento | 6 | - | - | - | - | - |
| med.premotora | 200 | 0 | 14.3 | movimiento | 5 | - | - | - | - | - |
| mes.ci | 140 | 407 | 0.5 | olfato_gusto | 0 | 2.75 | apetitivo | 3 | 1.9 | +0.25 |
| mes.cs | 200 | 1363 | 2.5 | tacto | 2 | 1.62 | apetitivo | 3 | 3.6 | +0.19 |
| mes.frm | 80 | 0 | 0.7 | trabajo | 0 | - | - | - | - | - |
| mes.ipn | 8 | 0 | 0.5 | apetitivo | 0 | - | - | - | - | - |
| mes.pag | 80 | 235 | 0.7 | trabajo | 0 | 0.00 | apetitivo | 0 | 0.0 | +0.00 |
| mes.ppn | 56 | 94 | 37.8 | trabajo | 4 | 21.83 | visual | 6 | 12.6 | -0.40 |
| mes.pretecto | 24 | 72 | 1.0 | tacto | 0 | 0.00 | apetitivo | 0 | 0.0 | +0.00 |
| mes.rafe_dorsal | 24 | 187 | 19.6 | trabajo | 3 | 10.68 | trabajo | 1 | 16.6 | -0.23 |
| mes.rafe_mediano | 12 | 0 | 17.0 | trabajo | 5 | - | - | - | - | - |
| mes.rmtg | 16 | 0 | 4.1 | trabajo | 6 | - | - | - | - | - |
| mes.rojo | 180 | 461 | 13.6 | movimiento | 5 | 31.86 | trabajo | 2 | 38.7 | +0.00 |
| olf.bulbo | 224 | 2210 | 4.4 | movimiento | 2 | 1.37 | trabajo | 1 | 3.8 | +0.09 |
| olf.piriforme | 400 | 9804 | 4.1 | movimiento | 4 | 1.05 | apetitivo | 1 | 2.0 | +0.19 |
| pon.coclear | 80 | 0 | 0.6 | olfato_gusto | 0 | - | - | - | - | - |
| pon.frp | 80 | 551 | 0.6 | movimiento | 0 | 0.00 | trabajo | 0 | 1.8 | +0.00 |
| pon.frpp | 36 | 94 | 0.7 | movimiento | 0 | 35.65 | movimiento | 4 | 9.8 | -0.13 |
| pon.lc | 20 | 89 | 2.7 | tacto | 4 | 0.00 | apetitivo | 0 | 0.0 | +0.00 |
| pon.np | 820 | 9769 | 0.6 | olfato_gusto | 0 | 1.80 | olfato_gusto | 2 | 1.6 | +0.07 |
| pon.oliva_sup | 40 | 0 | 0.4 | olfato_gusto | 0 | - | - | - | - | - |
| pon.omnipausa | 6 | 0 | 0.4 | olfato_gusto | 0 | - | - | - | - | - |
| pon.pb | 50 | 99 | 0.8 | tacto | 0 | 0.00 | apetitivo | 0 | 0.0 | +0.00 |
| pon.trigemino | 60 | 0 | 1.6 | movimiento | 1 | - | - | - | - | - |
| pon.vestibular | 80 | 0 | 0.6 | trabajo | 0 | - | - | - | - | - |
| prb.bnst | 40 | 478 | 0.5 | trabajo | 0 | 1.36 | olfato_gusto | 0 | 1.6 | -0.05 |
| prb.ch4 | 70 | 387 | 31.4 | trabajo | 2 | 0.81 | movimiento | 0 | 0.6 | -0.16 |
| prb.septum | 88 | 556 | 2.2 | olfato_gusto | 1 | 1.53 | tacto | 2 | 0.8 | +0.26 |
| sal.auto | 76 | 0 | 1.2 | tacto | 0 | - | - | - | - | - |
| sal.cuello | 12 | 96 | 1.7 | olfato_gusto | 1 | 456.34 | tacto | 3 | 1345.2 | +0.00 |
| sal.endo | 73 | 0 | 9.7 | movimiento | 5 | - | - | - | - | - |
| sal.facial | 24 | 245 | 1.1 | olfato_gusto | 0 | 21.95 | trabajo | 3 | 10.6 | +0.14 |
| sal.faringe | 16 | 190 | 4.6 | olfato_gusto | 1 | 4.43 | visual | 6 | 4.8 | +0.38 |
| sal.lengua | 16 | 159 | 1.3 | olfato_gusto | 0 | 1.71 | olfato_gusto | 1 | 3.7 | +0.57 |
| sal.masticacion | 16 | 192 | 1.5 | olfato_gusto | 0 | 0.99 | olfato_gusto | 0 | 1.0 | -0.07 |
| sal.medular | 160 | 1714 | 12.5 | movimiento | 5 | 1.63 | visual | 1 | 1.7 | -0.12 |
| sal.ocular | 36 | 0 | 2.7 | olfato_gusto | 2 | - | - | - | - | - |
| sal.respiracion | 8 | 0 | 3.5 | olfato_gusto | 4 | - | - | - | - | - |
| tal.an | 100 | 1645 | 173.1 | movimiento | 6 | 1.55 | olfato_gusto | 2 | 3.3 | -0.48 |
| tal.il | 100 | 0 | 14.4 | olfato_gusto | 6 | - | - | - | - | - |
| tal.lgn | 240 | 2774 | 8.1 | movimiento | 6 | 1.23 | tacto | 0 | 1.4 | -0.04 |
| tal.lm | 60 | 1298 | 407.8 | movimiento | 6 | 3.51 | movimiento | 4 | 0.9 | +0.11 |
| tal.lp | 120 | 2113 | 277.9 | movimiento | 6 | 43.49 | movimiento | 5 | 0.9 | +0.17 |
| tal.md | 220 | 5629 | 6.4 | olfato_gusto | 5 | 1.40 | tacto | 0 | 1.2 | +0.05 |
| tal.mgn | 140 | 1623 | 49.9 | movimiento | 6 | 0.80 | visual | 0 | 1.5 | +0.01 |
| tal.pulvinar | 280 | 4891 | 294.5 | movimiento | 6 | 1.86 | tacto | 4 | 0.9 | -0.04 |
| tal.trn | 240 | 2995 | 14.8 | movimiento | 6 | 0.93 | movimiento | 0 | 0.8 | +0.03 |
| tal.va | 140 | 1663 | 5.6 | olfato_gusto | 5 | 1.58 | tacto | 3 | 1.9 | +0.02 |
| tal.vl | 200 | 2303 | 10.5 | olfato_gusto | 6 | 1.90 | tacto | 4 | 0.9 | -0.01 |
| tal.vpl | 180 | 2094 | 54.6 | movimiento | 6 | 1.11 | trabajo | 0 | 1.6 | -0.09 |
| tal.vpm | 90 | 1052 | 60.5 | movimiento | 6 | 1.25 | tacto | 1 | 2.3 | -0.02 |
| tal.vpmpc | 30 | 346 | 112.4 | movimiento | 6 | 3.27 | trabajo | 3 | 1.5 | -0.27 |

## Señaladas

**Se activan y sus sinapsis cambian (entre paréntesis, en cuántos bloques)** · 18: cbl.zonas (1), gb.stn (1), gb.vta (4), hpt.vmh (4), mes.cs (3), mes.rojo (2), olf.bulbo (1), olf.piriforme (1), prb.septum (2), sal.medular (1), tal.an (2), tal.lm (4), tal.lp (5), tal.pulvinar (4), tal.va (3), tal.vl (4), tal.vpm (1), tal.vpmpc (3)

**Sus sinapsis cambian sin que cambie el reparto de su actividad** · 10: amg.cel (3), amg.come (2), amg.itc (3), cla.claustro (1), gb.accumbens (6), gb.caudate (6), gb.putamen (6), mes.ci (3), pon.np (2), sal.facial (3)

**Se activan y sus sinapsis no cambian más que en reposo** · 46: amg.bla (act ×3.1 en olfato_gusto, sin ×1.19), ctx.a1 (act ×9.0 en movimiento, sin ×0.96), ctx.acc (act ×9.8 en movimiento, sin ×0.97), ctx.angular (act ×8.3 en movimiento, sin ×1.02), ctx.broca (act ×9.1 en movimiento, sin ×1.04), ctx.dlpfc (act ×9.0 en movimiento, sin ×1.05), ctx.dmpfc (act ×8.0 en movimiento, sin ×1.16), ctx.entorhinal (act ×9.5 en movimiento, sin ×1.02), ctx.fef (act ×8.3 en movimiento, sin ×1.17), ctx.frontopolar (act ×9.7 en movimiento, sin ×1.03), ctx.fusiform (act ×9.0 en movimiento, sin ×0.97), ctx.insula_ant (act ×7.9 en movimiento, sin ×1.07), ctx.insula_post (act ×9.5 en olfato_gusto, sin ×1.00), ctx.itg (act ×9.3 en movimiento, sin ×1.00), ctx.m1 (act ×9.1 en movimiento, sin ×0.77), ctx.mtg (act ×10.5 en movimiento, sin ×0.98), ctx.ofc (act ×9.6 en movimiento, sin ×1.00), ctx.operculum (act ×9.0 en movimiento, sin ×1.08), ctx.parahippocampal (act ×10.0 en movimiento, sin ×1.03), ctx.pcc (act ×8.9 en movimiento, sin ×1.01), ctx.precuneus (act ×5.5 en movimiento, sin ×1.00), ctx.premotor (act ×8.8 en movimiento, sin ×1.06), ctx.retrosplenial (act ×8.0 en movimiento, sin ×0.92), ctx.s1 (act ×9.1 en olfato_gusto, sin ×1.08), ctx.sma (act ×11.0 en movimiento, sin ×0.96), ctx.smg (act ×6.3 en movimiento, sin ×1.03), ctx.spl (act ×7.3 en movimiento, sin ×0.95), ctx.stg (act ×8.4 en movimiento, sin ×1.04), ctx.temporal_pole (act ×9.7 en movimiento, sin ×1.08), ctx.v1 (act ×6.8 en movimiento, sin ×1.01), ctx.v2v3 (act ×8.2 en movimiento, sin ×1.02), ctx.v4 (act ×8.4 en movimiento, sin ×1.10), ctx.v5mt (act ×5.6 en movimiento, sin ×0.92), ctx.visual_assoc (act ×8.1 en movimiento, sin ×1.00), ctx.vlpfc (act ×9.8 en movimiento, sin ×1.20), ctx.vmpfc (act ×9.0 en movimiento, sin ×0.96), ctx.wernicke (act ×9.2 en movimiento, sin ×1.10), hip.ca1 (act ×1.9 en olfato_gusto, sin ×0.71), hip.ca3 (act ×1.8 en olfato_gusto, sin ×1.03), hip.sub (act ×1.9 en olfato_gusto, sin ×1.13), prb.ch4 (act ×31.4 en trabajo, sin ×0.81), tal.lgn (act ×8.1 en movimiento, sin ×1.23), tal.md (act ×6.4 en olfato_gusto, sin ×1.40), tal.mgn (act ×49.9 en movimiento, sin ×0.80), tal.trn (act ×14.8 en movimiento, sin ×0.93), tal.vpl (act ×54.6 en movimiento, sin ×1.11)

**Ni se activan ni cambian con ningún bloque** · 16: amg.cem (act ×0.8, sin ×0.87), bul.frb (act ×1.2, sin ×0.20), cbl.IX (act ×0.5, sin ×0.52), cbl.VI (act ×0.6, sin ×0.64), cbl.VIIB (act ×0.6, sin ×0.73), cbl.VIII (act ×0.7, sin ×0.85), cbl.X (act ×1.2, sin ×0.45), cbl.ant (act ×0.6, sin ×0.60), cbl.crusI (act ×0.5, sin ×0.83), cbl.crusII (act ×0.6, sin ×0.73), cbl.verm_ant (act ×1.4, sin ×0.65), cbl.verm_post (act ×1.0, sin ×0.37), hip.dg (act ×1.3, sin ×1.13), mes.pag (act ×0.7, sin ×0.00), pon.frp (act ×0.6, sin ×0.00), prb.bnst (act ×0.5, sin ×1.36)

**Se activan y no tienen ninguna sinapsis plástica de entrada** · 30: bul.cuneiforme (act ×4.2 en tacto), bul.deglucion (act ×14.3 en olfato_gusto), bul.gracil (act ×8.3 en movimiento), bul.lrn (act ×1.9 en olfato_gusto), bul.oliva (act ×49.3 en movimiento), bul.prebotzinger (act ×8.3 en movimiento), bul.rafe_magno (act ×9.0 en trabajo), bul.rafe_palido (act ×2.9 en olfato_gusto), bul.rvlm (act ×3.7 en trabajo), cbl.dentado (act ×2.0 en trabajo), cbl.fastigio (act ×1.8 en trabajo), cbl.interpuesto (act ×1.8 en trabajo), gb.snc (act ×3.8 en movimiento), gb.vp (act ×1.9 en movimiento), hpt.arc (act ×9.5 en movimiento), hpt.dmh (act ×3.0 en olfato_gusto), hpt.mamilar (act ×2.1 en olfato_gusto), hpt.mnpo (act ×79.6 en trabajo), hpt.tmn (act ×50.5 en trabajo), hpt.vlpo (act ×9.7 en trabajo), med.asta (act ×1.6 en trabajo), med.ia (act ×18.5 en movimiento), med.premotora (act ×14.3 en movimiento), mes.rafe_mediano (act ×17.0 en trabajo), mes.rmtg (act ×4.1 en trabajo), pon.trigemino (act ×1.6 en movimiento), sal.endo (act ×9.7 en movimiento), sal.ocular (act ×2.7 en olfato_gusto), sal.respiracion (act ×3.5 en olfato_gusto), tal.il (act ×14.4 en olfato_gusto)

**Sin sinapsis plásticas de entrada y sin activarse** · 13: bul.cvlm, bul.trigemino, gb.gpe, gb.gpi, gb.snr, hpt.scn, mes.frm, mes.ipn, pon.coclear, pon.oliva_sup, pon.omnipausa, pon.vestibular, sal.auto

**Con menos de 200 sinapsis plásticas a esta escala (no se juzgan)** · 15: bul.nts, epi.habenula, hpt.lh, hpt.mpo, hpt.pvn, mes.ppn, mes.pretecto, mes.rafe_dorsal, pon.frpp, pon.lc, pon.pb, sal.cuello, sal.faringe, sal.lengua, sal.masticacion

**Consigna de la corteza motora** (cambio medio, en octavas, por bloque): reposo 0.0000, reposo_b 0.0000, apetitivo 0.0001, visual 0.0001, tacto 0.0001, olfato_gusto 0.0002, movimiento 0.0001, trabajo 0.0001

