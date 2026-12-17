"""Resumen corto de las rondas de un alumno: python entrenamiento/registros/resumen.py Claudio"""
import ast, glob, os, re, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
alumno = sys.argv[1] if len(sys.argv) > 1 else 'Claudio'
MEDIDA = dict(mirar='error_medio', comer='bocados', andar='metros', ir_a_comida='bocados', buscar='bocados',
              volver_a_casa='en_casa', descansar='sentado_s', dormir='tumbado_s')
print(f"{'ronda':<6}{'lección':<15}{'parte antes':>12}{'después':>9}{'acierto':>9}{'→':>3}{'':>7}  medida antes → después   premios/min  DA")
for f in sorted(glob.glob(os.path.join(AQUI, f'{alumno}_ronda_*.log'))):
    ronda = re.search(r'ronda_(\d+)', f).group(1)
    antes, entren = {}, {}
    for l in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'== (\w+), (antes|después): (\{.*\})', l)
        if m:
            d = ast.literal_eval(m.group(3))
            if m.group(2) == 'antes':
                antes[m.group(1)] = d
            else:
                a, n = antes.get(m.group(1), {}), m.group(1)
                k = MEDIDA.get(n)
                k = k if k in d else next((x for x in d if x not in ('alfa', 'acierto', 'ganancia', 'parte', 'premios', 'segundos', 'reloj_s', 'da_accumbens', 'vta_hz')), None)
                e = entren.get(n, [])
                pm = np.mean([x[0] for x in e]) if e else float('nan')
                da = np.mean([x[1] for x in e]) if e else float('nan')
                al = e[-1][2] if e else float('nan')
                print(f"{ronda:<6}{n:<15}{a.get('parte', float('nan')):>12.4f}{d['parte']:>9.4f}{a.get('acierto', 0):>9.3f} →{d['acierto']:>7.3f}  {k}: {a.get(k)} → {d.get(k)}   {pm:5.1f}  {da:.2f}  α {al:.2f}")
        m = re.match(r'entrena (\w+)\s+α ([\d.]+).*premios\s+(\d+)\s+DA ([\d.]+).*\(([\d.]+) s\)', l)
        if m:
            entren.setdefault(m.group(1), []).append((float(m.group(3)), float(m.group(4)), float(m.group(2))))
