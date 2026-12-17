#!/bin/bash
# espera (hasta 9,5 min) a que acabe la ronda $1 de Claudio; al acabar, la resume
cd "$(dirname "$0")/../.."
f=entrenamiento/registros/Claudio_ronda_$1.log
n=0; until grep -q "^fin" $f 2>/dev/null || [ $n -ge 57 ]; do sleep 10; n=$((n+1)); done
if grep -q "^fin" $f 2>/dev/null; then
  grep "^fin" $f
  PYTHONIOENCODING=utf-8 python entrenamiento/registros/resumen.py Claudio | grep "^$1" | cut -c7-125
  PYTHONIOENCODING=utf-8 python -c "
import numpy as np
c=np.load('entrenamiento/alumnos/Claudio/cerebro/consigna.npy'); m=c!=1; x=c[m]
print('consigna: desv log2 %.2f; tope alto %d, tope bajo %d, >2x %d, <0.5x %d de %d' % (np.log2(x).std(), (x>3.9).sum(), (x<0.26).sum(), (x>2).sum(), (x<.5).sum(), x.size))"
else
  echo "episodios: $(grep -c '^entrena' $f 2>/dev/null)"
fi
