# Batería de aprendizaje general · p42_humo

Plantilla `resultados\estado_adulto_0.02`, escala 0.02.  Bloques de 4 s; todo entra por los sentidos del cuerpo.

- **act**: cuánto cambia el reparto de la actividad entre las neuronas de la región respecto del primer reposo, dividido entre lo que cambia de un reposo al siguiente (1 = como el azar).
- **sin**: dispersión, entre las neuronas de la región, del cambio medio de sus sinapsis plásticas excitadoras de entrada, dividida entre la del reposo (1 = como sin hacer nada).  Si unas neuronas aprenden y otras no, sube.
- **neto**: cambio medio con signo de cada vía que llega a la región, entre el del reposo.
- **r**: correlación, entre neuronas, de cuánto se activó cada una con cuánto cambiaron sus entradas.

## Por bloque

| Bloque | Regiones más activadas (act) | Regiones cuyas sinapsis más cambian (sin; n = neto) |
|---|---|---|
| música: melodía con compás | bul.prebotzinger ×4.3, mes.rafe_mediano ×2.2, mes.rafe_dorsal ×2.2, mes.ppn ×2.1, bul.cvlm ×2.0, pon.frpp ×1.8, tal.va ×1.7, hpt.mpo ×1.5, amg.itc ×1.5 | olf.bulbo ×239544.8, hip.sub ×29.9 (n ×42), tal.vpl ×2.9, cbl.VI ×2.1, hip.ca3 ×2.1, ctx.retrosplenial ×1.5, cbl.verm_ant ×1.5, cbl.ant ×1.0 (n ×3) |
| movimiento guiado por el maestro (andar y comer) | mes.rafe_mediano ×31.0, hip.dg ×17.2, bul.deglucion ×9.9, hip.sub ×8.6, hip.ca1 ×6.9, mes.pretecto ×6.3, gb.accumbens ×6.2, hpt.mamilar ×5.6, med.asta ×5.6, bul.nts ×4.3 | olf.bulbo ×56518.0, tal.lp ×19734.8, tal.lm ×3592.2, hip.sub ×7.1 (n ×17) |

## Por región

| Región | Neuronas | Sinapsis plásticas exc. | Mayor act (×) | En | Bloques activada | Mayor sin (×) | En | Bloques con cambio | Mayor neto (×) | r en su bloque más activo |
|---|---:|---:|---:|---|---:|---:|---|---:|---:|---:|
| amg.bla | 60 | 3802 | 1.1 | movimiento | 0 | 0.27 | musica | 0 | 1.2 | +0.14 |
| amg.cel | 12 | 72 | 0.9 | musica | 0 | 47176.42 | movimiento | 1 | 1351.3 | +0.00 |
| amg.cem | 12 | 95 | 0.8 | musica | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| amg.come | 12 | 119 | 0.7 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| amg.itc | 12 | 143 | 1.8 | movimiento | 2 | 24910.33 | movimiento | 1 | 933.4 | -0.16 |
| bul.cuneiforme | 12 | 0 | 1.2 | movimiento | 0 | - | - | - | - | - |
| bul.cvlm | 12 | 0 | 2.0 | musica | 1 | - | - | - | - | - |
| bul.deglucion | 24 | 0 | 9.9 | movimiento | 1 | - | - | - | - | - |
| bul.frb | 16 | 112 | 1.0 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| bul.gracil | 12 | 0 | 0.7 | musica | 0 | - | - | - | - | - |
| bul.lrn | 12 | 0 | 1.1 | movimiento | 0 | - | - | - | - | - |
| bul.nts | 24 | 24 | 4.3 | movimiento | 1 | 0.00 | musica | 2 | 20355.6 | +0.00 |
| bul.oliva | 20 | 0 | 3.1 | movimiento | 1 | - | - | - | - | - |
| bul.prebotzinger | 12 | 0 | 4.3 | musica | 1 | - | - | - | - | - |
| bul.rafe_magno | 6 | 0 | 0.6 | musica | 0 | - | - | - | - | - |
| bul.rafe_palido | 12 | 0 | 1.4 | movimiento | 0 | - | - | - | - | - |
| bul.rvlm | 12 | 0 | 0.4 | movimiento | 0 | - | - | - | - | - |
| bul.trigemino | 12 | 0 | 0.7 | musica | 0 | - | - | - | - | - |
| cbl.IX | 7686 | 36000 | 1.0 | movimiento | 0 | 0.67 | musica | 0 | 0.3 | +0.04 |
| cbl.VI | 12794 | 36000 | 0.7 | movimiento | 0 | 2.14 | musica | 1 | 1.8 | -0.05 |
| cbl.VIIB | 8964 | 36000 | 1.2 | movimiento | 0 | 1.35 | musica | 0 | 1.0 | +0.56 |
| cbl.VIII | 11518 | 36000 | 0.9 | movimiento | 0 | 1.18 | musica | 0 | 0.6 | -0.34 |
| cbl.X | 5134 | 36000 | 0.8 | movimiento | 0 | 0.74 | musica | 0 | 0.4 | -0.02 |
| cbl.ant | 12794 | 36000 | 1.0 | movimiento | 0 | 0.96 | musica | 1 | 2.9 | +0.09 |
| cbl.crusI | 24310 | 71542 | 1.6 | movimiento | 1 | 0.69 | musica | 0 | 0.8 | +0.46 |
| cbl.crusII | 21754 | 66000 | 1.4 | movimiento | 0 | 0.63 | musica | 0 | 0.3 | +0.56 |
| cbl.dentado | 32 | 0 | 0.8 | movimiento | 0 | - | - | - | - | - |
| cbl.fastigio | 24 | 0 | 2.1 | movimiento | 1 | - | - | - | - | - |
| cbl.interpuesto | 24 | 0 | 3.6 | movimiento | 1 | - | - | - | - | - |
| cbl.verm_ant | 10240 | 36000 | 0.9 | movimiento | 0 | 1.49 | musica | 1 | 0.7 | -0.17 |
| cbl.verm_post | 12794 | 36000 | 0.9 | movimiento | 0 | 0.52 | musica | 0 | 0.5 | -0.07 |
| cla.claustro | 24 | 379 | 1.3 | movimiento | 0 | 0.77 | movimiento | 0 | 0.4 | +0.08 |
| ctx.a1 | 256 | 9500 | 1.6 | movimiento | 1 | 0.80 | musica | 0 | 0.5 | +0.09 |
| ctx.acc | 800 | 53816 | 1.2 | movimiento | 0 | 0.68 | musica | 0 | 0.5 | +0.02 |
| ctx.angular | 960 | 50121 | 1.5 | movimiento | 0 | 1.09 | musica | 0 | 0.6 | +0.04 |
| ctx.broca | 642 | 34941 | 1.9 | movimiento | 1 | 1.00 | musica | 0 | 0.7 | +0.04 |
| ctx.dlpfc | 1924 | 116302 | 1.2 | movimiento | 0 | 1.14 | musica | 0 | 0.4 | +0.00 |
| ctx.dmpfc | 960 | 42451 | 1.2 | movimiento | 0 | 0.68 | musica | 0 | 0.6 | +0.07 |
| ctx.entorhinal | 258 | 15857 | 1.9 | movimiento | 1 | 0.70 | musica | 0 | 0.6 | +0.05 |
| ctx.fef | 322 | 13783 | 1.8 | movimiento | 1 | 0.93 | musica | 0 | 0.7 | +0.16 |
| ctx.frontopolar | 800 | 33544 | 1.2 | movimiento | 0 | 0.80 | musica | 0 | 0.9 | +0.10 |
| ctx.fusiform | 960 | 44675 | 1.5 | movimiento | 1 | 0.80 | musica | 0 | 0.7 | +0.07 |
| ctx.insula_ant | 384 | 22801 | 1.7 | movimiento | 1 | 0.57 | musica | 0 | 0.7 | +0.01 |
| ctx.insula_post | 386 | 15101 | 1.6 | movimiento | 1 | 1.11 | musica | 0 | 1.7 | +0.10 |
| ctx.itg | 1276 | 56593 | 1.4 | movimiento | 0 | 0.67 | musica | 0 | 0.5 | +0.03 |
| ctx.m1 | 800 | 40684 | 1.7 | movimiento | 1 | 0.98 | musica | 0 | 0.6 | +0.07 |
| ctx.mtg | 1442 | 67633 | 1.4 | movimiento | 0 | 1.12 | musica | 0 | 0.4 | +0.02 |
| ctx.ofc | 1122 | 68585 | 1.3 | movimiento | 0 | 0.47 | musica | 0 | 0.3 | +0.01 |
| ctx.operculum | 476 | 20151 | 1.2 | movimiento | 0 | 1.20 | musica | 0 | 0.8 | +0.04 |
| ctx.parahippocampal | 478 | 23066 | 1.2 | movimiento | 0 | 1.06 | musica | 0 | 1.0 | +0.11 |
| ctx.pcc | 640 | 32725 | 1.1 | movimiento | 0 | 0.73 | musica | 0 | 0.9 | +0.02 |
| ctx.precuneus | 960 | 43435 | 1.4 | movimiento | 0 | 0.59 | musica | 0 | 0.5 | +0.00 |
| ctx.premotor | 958 | 62123 | 2.1 | movimiento | 1 | 0.95 | musica | 0 | 0.6 | -0.01 |
| ctx.retrosplenial | 322 | 13936 | 1.0 | movimiento | 0 | 1.52 | musica | 1 | 0.7 | +0.09 |
| ctx.s1 | 958 | 43051 | 1.4 | movimiento | 0 | 0.49 | musica | 0 | 0.7 | +0.00 |
| ctx.sma | 478 | 26011 | 1.5 | movimiento | 0 | 0.90 | musica | 0 | 0.7 | +0.12 |
| ctx.smg | 960 | 46844 | 1.3 | movimiento | 0 | 1.15 | musica | 0 | 0.7 | +0.05 |
| ctx.spl | 1276 | 72783 | 1.3 | movimiento | 0 | 0.79 | musica | 0 | 0.6 | +0.05 |
| ctx.stg | 960 | 46409 | 1.4 | movimiento | 0 | 0.87 | musica | 0 | 0.7 | +0.01 |
| ctx.temporal_pole | 640 | 33631 | 1.3 | movimiento | 0 | 1.06 | musica | 0 | 0.6 | +0.06 |
| ctx.v1 | 1444 | 54476 | 1.3 | movimiento | 0 | 0.61 | musica | 0 | 0.8 | +0.03 |
| ctx.v2v3 | 1600 | 74081 | 1.3 | movimiento | 0 | 0.88 | musica | 0 | 0.7 | +0.04 |
| ctx.v4 | 642 | 27983 | 1.6 | movimiento | 1 | 0.63 | musica | 0 | 0.4 | +0.16 |
| ctx.v5mt | 256 | 10174 | 1.2 | movimiento | 0 | 0.67 | musica | 0 | 1.1 | +0.19 |
| ctx.visual_assoc | 1276 | 58242 | 1.4 | movimiento | 0 | 0.71 | musica | 0 | 0.9 | +0.01 |
| ctx.vlpfc | 642 | 30733 | 1.5 | movimiento | 0 | 0.80 | musica | 0 | 0.6 | -0.06 |
| ctx.vmpfc | 800 | 43219 | 1.4 | movimiento | 0 | 0.77 | musica | 0 | 0.6 | +0.07 |
| ctx.wernicke | 476 | 24759 | 1.8 | movimiento | 1 | 0.97 | musica | 0 | 0.5 | +0.02 |
| epi.habenula | 24 | 36 | 0.6 | musica | 0 | 0.36 | musica | 0 | 0.6 | +1.00 |
| gb.accumbens | 84 | 4770 | 6.2 | movimiento | 1 | 1.39 | musica | 0 | 0.8 | +0.10 |
| gb.caudate | 136 | 6217 | 4.1 | movimiento | 1 | 0.96 | musica | 0 | 1.3 | +0.16 |
| gb.gpe | 20 | 0 | 0.3 | movimiento | 0 | - | - | - | - | - |
| gb.gpi | 12 | 0 | 0.1 | movimiento | 0 | - | - | - | - | - |
| gb.putamen | 172 | 9156 | 2.5 | movimiento | 1 | 1.03 | musica | 0 | 1.3 | +0.06 |
| gb.snc | 12 | 0 | 2.3 | movimiento | 1 | - | - | - | - | - |
| gb.snr | 14 | 0 | 0.2 | movimiento | 0 | - | - | - | - | - |
| gb.stn | 12 | 160 | 0.4 | movimiento | 0 | 0.26 | musica | 0 | 0.4 | -0.08 |
| gb.vp | 12 | 0 | 0.5 | movimiento | 0 | - | - | - | - | - |
| gb.vta | 24 | 108 | 1.6 | movimiento | 1 | 0.66 | musica | 0 | 0.4 | +0.25 |
| hip.ca1 | 80 | 2694 | 6.9 | movimiento | 1 | 0.84 | musica | 0 | 0.5 | -0.03 |
| hip.ca3 | 56 | 1426 | 4.0 | movimiento | 1 | 2.06 | musica | 1 | 0.5 | -0.22 |
| hip.dg | 108 | 1067 | 17.2 | movimiento | 1 | 1.03 | movimiento | 0 | 0.6 | +0.16 |
| hip.sub | 26 | 464 | 8.6 | movimiento | 1 | 29.86 | musica | 2 | 42.4 | -0.15 |
| hpt.arc | 24 | 0 | 1.3 | movimiento | 0 | - | - | - | - | - |
| hpt.dmh | 12 | 0 | 0.9 | movimiento | 0 | - | - | - | - | - |
| hpt.lh | 36 | 72 | 2.2 | movimiento | 1 | 0.13 | movimiento | 0 | 0.1 | -0.28 |
| hpt.mamilar | 12 | 0 | 5.6 | movimiento | 1 | - | - | - | - | - |
| hpt.mnpo | 12 | 0 | 0.5 | musica | 0 | - | - | - | - | - |
| hpt.mpo | 48 | 94 | 1.5 | musica | 1 | 1.00 | musica | 0 | 0.4 | -0.33 |
| hpt.pvn | 12 | 47 | 0.2 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| hpt.scn | 12 | 0 | 0.7 | movimiento | 0 | - | - | - | - | - |
| hpt.tmn | 12 | 0 | 1.1 | musica | 0 | - | - | - | - | - |
| hpt.vlpo | 12 | 0 | 1.0 | musica | 0 | - | - | - | - | - |
| hpt.vmh | 12 | 120 | 1.8 | movimiento | 1 | 0.01 | movimiento | 0 | 0.1 | -0.31 |
| med.asta | 28 | 0 | 5.6 | movimiento | 1 | - | - | - | - | - |
| med.ia | 80 | 0 | 3.0 | movimiento | 1 | - | - | - | - | - |
| med.premotora | 80 | 0 | 3.2 | movimiento | 1 | - | - | - | - | - |
| mes.ci | 28 | 83 | 0.8 | movimiento | 0 | 0.06 | musica | 2 | 754.8 | +0.98 |
| mes.cs | 40 | 277 | 1.8 | movimiento | 1 | 0.07 | movimiento | 0 | 0.1 | -0.11 |
| mes.frm | 16 | 0 | 1.2 | movimiento | 0 | - | - | - | - | - |
| mes.ipn | 6 | 0 | 0.5 | movimiento | 0 | - | - | - | - | - |
| mes.pag | 24 | 48 | 1.7 | movimiento | 1 | 0.00 | musica | 0 | 0.0 | +0.00 |
| mes.ppn | 24 | 48 | 2.1 | musica | 1 | 0.33 | movimiento | 0 | 0.3 | -0.90 |
| mes.pretecto | 12 | 35 | 6.3 | movimiento | 1 | 0.00 | musica | 0 | 0.0 | +0.00 |
| mes.rafe_dorsal | 6 | 48 | 2.2 | musica | 2 | 0.00 | musica | 0 | 0.0 | +0.00 |
| mes.rafe_mediano | 6 | 0 | 31.0 | movimiento | 2 | - | - | - | - | - |
| mes.rmtg | 12 | 0 | 1.0 | musica | 0 | - | - | - | - | - |
| mes.rojo | 24 | 174 | 0.3 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| olf.bulbo | 96 | 446 | 3.2 | movimiento | 1 | 239544.80 | musica | 2 | 0.9 | -0.17 |
| olf.piriforme | 80 | 1989 | 1.0 | movimiento | 0 | 1.13 | musica | 0 | 1.3 | +0.00 |
| pon.coclear | 16 | 0 | 0.9 | musica | 0 | - | - | - | - | - |
| pon.frp | 16 | 110 | 0.6 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| pon.frpp | 24 | 47 | 1.8 | musica | 1 | 0.00 | musica | 0 | 0.0 | +0.00 |
| pon.lc | 12 | 53 | 0.9 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| pon.np | 164 | 1963 | 0.5 | movimiento | 0 | 0.05 | movimiento | 0 | 0.1 | +0.07 |
| pon.oliva_sup | 12 | 0 | 0.8 | movimiento | 0 | - | - | - | - | - |
| pon.omnipausa | 6 | 0 | 0.9 | musica | 0 | - | - | - | - | - |
| pon.pb | 12 | 24 | 1.1 | musica | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| pon.trigemino | 12 | 0 | 0.9 | movimiento | 0 | - | - | - | - | - |
| pon.vestibular | 16 | 0 | 0.5 | movimiento | 0 | - | - | - | - | - |
| prb.bnst | 12 | 141 | 1.2 | movimiento | 0 | 281701.11 | musica | 2 | 7173.3 | -0.12 |
| prb.ch4 | 24 | 120 | 1.1 | movimiento | 0 | 42751.68 | movimiento | 1 | 693.1 | -0.60 |
| prb.septum | 36 | 168 | 3.3 | movimiento | 1 | 2.46 | musica | 1 | 2.6 | +0.09 |
| sal.auto | 68 | 0 | 1.9 | movimiento | 1 | - | - | - | - | - |
| sal.cuello | 8 | 64 | 1.2 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| sal.endo | 68 | 0 | 4.7 | movimiento | 2 | - | - | - | - | - |
| sal.facial | 8 | 88 | 1.1 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| sal.faringe | 8 | 96 | 1.4 | movimiento | 0 | 102313.47 | movimiento | 1 | 3357.4 | -0.23 |
| sal.lengua | 8 | 80 | 0.7 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| sal.masticacion | 8 | 94 | 1.8 | movimiento | 1 | 171183.13 | movimiento | 1 | 2036.4 | -0.32 |
| sal.medular | 80 | 872 | 2.0 | movimiento | 1 | 1.30 | musica | 0 | 0.3 | +0.06 |
| sal.ocular | 36 | 0 | 0.5 | musica | 0 | - | - | - | - | - |
| sal.respiracion | 8 | 0 | 1.3 | musica | 0 | - | - | - | - | - |
| tal.an | 20 | 337 | 1.9 | movimiento | 1 | 0.86 | musica | 0 | 0.5 | -0.38 |
| tal.il | 20 | 0 | 1.2 | musica | 0 | - | - | - | - | - |
| tal.lgn | 48 | 565 | 1.3 | musica | 0 | 0.90 | musica | 0 | 0.5 | -0.10 |
| tal.lm | 12 | 262 | 0.5 | musica | 0 | 3592.23 | movimiento | 1 | 0.2 | +0.00 |
| tal.lp | 24 | 429 | 0.5 | musica | 0 | 19734.78 | movimiento | 1 | 0.1 | +0.00 |
| tal.md | 44 | 1143 | 0.7 | movimiento | 0 | 1.16 | musica | 0 | 0.4 | -0.19 |
| tal.mgn | 28 | 335 | 1.0 | movimiento | 0 | 0.15 | movimiento | 0 | 0.1 | -0.10 |
| tal.pulvinar | 56 | 993 | 1.1 | musica | 0 | 0.07 | movimiento | 0 | 0.1 | +0.00 |
| tal.trn | 48 | 601 | 0.3 | movimiento | 0 | 0.00 | musica | 0 | 0.0 | +0.00 |
| tal.va | 28 | 330 | 2.5 | movimiento | 2 | 0.19 | movimiento | 0 | 0.3 | -0.02 |
| tal.vl | 40 | 475 | 1.0 | movimiento | 0 | 0.58 | musica | 0 | 0.4 | -0.18 |
| tal.vpl | 36 | 421 | 0.5 | musica | 0 | 2.89 | musica | 1 | 0.5 | +0.20 |
| tal.vpm | 18 | 215 | 0.8 | musica | 0 | 0.98 | musica | 0 | 0.1 | -0.20 |
| tal.vpmpc | 12 | 144 | 0.9 | musica | 0 | 0.46 | musica | 0 | 0.7 | -0.23 |

## Señaladas

**Se activan y sus sinapsis cambian (entre paréntesis, en cuántos bloques)** · 3: hip.ca3 (1), hip.sub (2), olf.bulbo (2)

**Sus sinapsis cambian sin que cambie el reparto de su actividad** · 7: cbl.VI (1), cbl.ant (1), cbl.verm_ant (1), ctx.retrosplenial (1), tal.lm (1), tal.lp (1), tal.vpl (1)

**Se activan y sus sinapsis no cambian más que en reposo** · 21: cbl.crusI (act ×1.6 en movimiento, sin ×0.69), ctx.a1 (act ×1.6 en movimiento, sin ×0.80), ctx.broca (act ×1.9 en movimiento, sin ×1.00), ctx.entorhinal (act ×1.9 en movimiento, sin ×0.70), ctx.fef (act ×1.8 en movimiento, sin ×0.93), ctx.fusiform (act ×1.5 en movimiento, sin ×0.80), ctx.insula_ant (act ×1.7 en movimiento, sin ×0.57), ctx.insula_post (act ×1.6 en movimiento, sin ×1.11), ctx.m1 (act ×1.7 en movimiento, sin ×0.98), ctx.premotor (act ×2.1 en movimiento, sin ×0.95), ctx.v4 (act ×1.6 en movimiento, sin ×0.63), ctx.wernicke (act ×1.8 en movimiento, sin ×0.97), gb.accumbens (act ×6.2 en movimiento, sin ×1.39), gb.caudate (act ×4.1 en movimiento, sin ×0.96), gb.putamen (act ×2.5 en movimiento, sin ×1.03), hip.ca1 (act ×6.9 en movimiento, sin ×0.84), hip.dg (act ×17.2 en movimiento, sin ×1.03), mes.cs (act ×1.8 en movimiento, sin ×0.07), sal.medular (act ×2.0 en movimiento, sin ×1.30), tal.an (act ×1.9 en movimiento, sin ×0.86), tal.va (act ×2.5 en movimiento, sin ×0.19)

**Ni se activan ni cambian con ningún bloque** · 41: amg.bla (act ×1.1, sin ×0.27), cbl.IX (act ×1.0, sin ×0.67), cbl.VIIB (act ×1.2, sin ×1.35), cbl.VIII (act ×0.9, sin ×1.18), cbl.X (act ×0.8, sin ×0.74), cbl.crusII (act ×1.4, sin ×0.63), cbl.verm_post (act ×0.9, sin ×0.52), cla.claustro (act ×1.3, sin ×0.77), ctx.acc (act ×1.2, sin ×0.68), ctx.angular (act ×1.5, sin ×1.09), ctx.dlpfc (act ×1.2, sin ×1.14), ctx.dmpfc (act ×1.2, sin ×0.68), ctx.frontopolar (act ×1.2, sin ×0.80), ctx.itg (act ×1.4, sin ×0.67), ctx.mtg (act ×1.4, sin ×1.12), ctx.ofc (act ×1.3, sin ×0.47), ctx.operculum (act ×1.2, sin ×1.20), ctx.parahippocampal (act ×1.2, sin ×1.06), ctx.pcc (act ×1.1, sin ×0.73), ctx.precuneus (act ×1.4, sin ×0.59), ctx.s1 (act ×1.4, sin ×0.49), ctx.sma (act ×1.5, sin ×0.90), ctx.smg (act ×1.3, sin ×1.15), ctx.spl (act ×1.3, sin ×0.79), ctx.stg (act ×1.4, sin ×0.87), ctx.temporal_pole (act ×1.3, sin ×1.06), ctx.v1 (act ×1.3, sin ×0.61), ctx.v2v3 (act ×1.3, sin ×0.88), ctx.v5mt (act ×1.2, sin ×0.67), ctx.visual_assoc (act ×1.4, sin ×0.71), ctx.vlpfc (act ×1.5, sin ×0.80), ctx.vmpfc (act ×1.4, sin ×0.77), olf.piriforme (act ×1.0, sin ×1.13), pon.np (act ×0.5, sin ×0.05), tal.lgn (act ×1.3, sin ×0.90), tal.md (act ×0.7, sin ×1.16), tal.mgn (act ×1.0, sin ×0.15), tal.pulvinar (act ×1.1, sin ×0.07), tal.trn (act ×0.3, sin ×0.00), tal.vl (act ×1.0, sin ×0.58), tal.vpm (act ×0.8, sin ×0.98)

**Se activan y no tienen ninguna sinapsis plástica de entrada** · 14: bul.cvlm (act ×2.0 en musica), bul.deglucion (act ×9.9 en movimiento), bul.oliva (act ×3.1 en movimiento), bul.prebotzinger (act ×4.3 en musica), cbl.fastigio (act ×2.1 en movimiento), cbl.interpuesto (act ×3.6 en movimiento), gb.snc (act ×2.3 en movimiento), hpt.mamilar (act ×5.6 en movimiento), med.asta (act ×5.6 en movimiento), med.ia (act ×3.0 en movimiento), med.premotora (act ×3.2 en movimiento), mes.rafe_mediano (act ×31.0 en movimiento), sal.auto (act ×1.9 en movimiento), sal.endo (act ×4.7 en movimiento)

**Sin sinapsis plásticas de entrada y sin activarse** · 29: bul.cuneiforme, bul.gracil, bul.lrn, bul.rafe_magno, bul.rafe_palido, bul.rvlm, bul.trigemino, cbl.dentado, gb.gpe, gb.gpi, gb.snr, gb.vp, hpt.arc, hpt.dmh, hpt.mnpo, hpt.scn, hpt.tmn, hpt.vlpo, mes.frm, mes.ipn, mes.rmtg, pon.coclear, pon.oliva_sup, pon.omnipausa, pon.trigemino, pon.vestibular, sal.ocular, sal.respiracion, tal.il

**Con menos de 200 sinapsis plásticas a esta escala (no se juzgan)** · 32: amg.cel, amg.cem, amg.come, amg.itc, bul.frb, bul.nts, epi.habenula, gb.stn, gb.vta, hpt.lh, hpt.mpo, hpt.pvn, hpt.vmh, mes.ci, mes.pag, mes.ppn, mes.pretecto, mes.rafe_dorsal, mes.rojo, pon.frp, pon.frpp, pon.lc, pon.pb, prb.bnst, prb.ch4, prb.septum, sal.cuello, sal.facial, sal.faringe, sal.lengua, sal.masticacion, tal.vpmpc

**Consigna de la corteza motora** (cambio medio, en octavas, por bloque): reposo 0.0000, reposo_b 0.0000, musica 0.0000, movimiento 0.0000

