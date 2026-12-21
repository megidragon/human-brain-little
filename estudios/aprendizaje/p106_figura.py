"""Mapa de los ocho minutos de evaluación de P106, en la misma escala espacial."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from p106_analisis import leer, medidas, FIN, LAVADO, POST


def coordenadas(d):
    a = FIN + LAVADO
    psi = np.radians(d['rumbo'][a])
    dx, dz = (d[k][a:] - d[k][a] for k in ('x', 'z'))
    return -np.cos(psi)*dx - np.sin(psi)*dz, -np.sin(psi)*dx + np.cos(psi)*dz


def numero(valor):
    return f'{valor:.2f}'.replace('.', ',').replace('-', '−')


def dibujar(carpeta, salida):
    ensayos = {}
    for i in (1, 2):
        for mensaje in ('original', 'centrado'):
            for modo in ('con', 'aco'):
                d = leer(carpeta / f'{mensaje}_{modo}{i}.npz')
                ensayos[i, mensaje, modo] = (*coordenadas(d), medidas(d, FIN+LAVADO, FIN+LAVADO+POST))
    limite = int(np.ceil(max(np.abs([x, y]).max() for x, y, _ in ensayos.values()) + 0.25))
    tinta, texto, fondo = '#172d40', '#43586a', '#f7f8fa'
    colores = {'con': '#00756e', 'aco': '#ad5429'}
    fig = plt.figure(figsize=(14, 10), facecolor=fondo)
    fig.text(0.055, 0.943, 'P106    /    MARCHA SIN PREMIO                                     21 DIC 2026',
             fontsize=10, weight='bold', color=texto)
    fig.text(0.055, 0.883, '¿Dónde termina el cuerpo después de un minuto?',
             fontsize=25, color=tinta, weight='bold')
    fig.text(0.055, 0.841, 'Cada línea sigue una evaluación de 60 s. El rumbo de partida apunta hacia arriba. '
             'Cada cuadrado de la rejilla mide 1 m de lado.', fontsize=12, color=texto)
    for (i, mensaje, modo), (x, y, r) in ensayos.items():
        col = 2 * int(mensaje == 'centrado') + int(modo == 'aco')
        left, bottom = 0.054 + 0.229*col, 0.492 - 0.369*(i-1)
        ax = fig.add_axes((left, bottom, 0.204, 0.248))
        ax.set_aspect('equal')
        ax.set_axisbelow(True)
        ax.set_xticks(np.arange(-limite, limite+1))
        ax.set_yticks(np.arange(-limite, limite+1))
        ax.set(xlim=(-limite, limite), ylim=(-limite, limite))
        ax.tick_params(length=0, labelleft=False, labelbottom=False)
        ax.grid(color='#e1e6eb', linewidth=0.8)
        ax.spines[:].set_color('#d6dfe5')
        color = colores[modo]
        ax.plot(x, y, lw=1.5, color=color, alpha=0.84)
        ax.scatter(0, 0, c='white', edgecolors=tinta, linewidths=1.4, s=52, zorder=3)
        ax.scatter(x[-1], y[-1], c=color, edgecolors='white', s=58, marker='D', zorder=4)
        condicion = 'Contingente' if modo == 'con' else 'Acoplado'
        ax.text(0, 1.15, f'Ruido {i}  /  {mensaje}', transform=ax.transAxes,
                fontsize=10, color=texto)
        ax.text(0, 1.045, condicion, transform=ax.transAxes, fontsize=14, color=color, weight='bold')
        ax.text(0, -0.095, f"Avance {numero(r['avance_rumbo_m'])} m", transform=ax.transAxes,
                fontsize=11, color=tinta, weight='bold')
        ax.text(0, -0.178, f"Del origen al final {numero(r['desplazamiento_m'])} m",
                transform=ax.transAxes, fontsize=10, color=texto)
    fig.text(0.055, 0.025, 'El círculo marca la salida y el rombo la llegada. El avance suma los pasos en el '
             'rumbo de cada instante y descuenta los retrocesos.', fontsize=11, color=texto)
    fig.savefig(salida, dpi=135)
    plt.close(fig)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('carpeta', type=Path)
    p.add_argument('salida', type=Path)
    dibujar(**vars(p.parse_args()))
