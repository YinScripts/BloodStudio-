#!/usr/bin/env python3
"""Verifica el fixture emitido por model_xml; --rojo tambien comprueba un round trip."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'fixtures' / 'modelo_ejemplo.rbxmx'
EXPECTED = [
    ('Pieza 1', (2.0, 3.0, -1.0), (2.0, 2.0, 2.0), 0xA4D394),
    ('Pieza 2', (0.0, 0.0, 0.0), (1.0, 1.0, 1.0), 0xB9CDE2),
]

def verify(path):
    root = ET.parse(path).getroot()
    if root.tag != 'roblox' or root.get('version') != '4':
        raise AssertionError('La raiz no es Roblox XML version 4')
    items = [x for x in root.iter('Item') if x.get('class') == 'Part']
    if len(items) != len(EXPECTED):
        raise AssertionError(f'Se esperaban {len(EXPECTED)} piezas; hay {len(items)}')
    seen = set()
    for item, (name, xyz, size, color) in zip(items, EXPECTED):
        ref = item.get('referent')
        if not ref or ref in seen or ref == 'null':
            raise AssertionError('Identificador de pieza invalido o repetido')
        seen.add(ref)
        properties = item.find('Properties')
        data = {p.get('name'): p for p in properties}
        position = tuple(float(data['CFrame'].find(axis).text) for axis in ('X','Y','Z'))
        dimensions = tuple(float(data['size'].find(axis).text) for axis in ('X','Y','Z'))
        if data['Name'].text != name or position != xyz or dimensions != size:
            raise AssertionError(f'Propiedades incorrectas: {name}')
        if int(data['Color3uint8'].text) & 0xFFFFFF != color or data['Anchored'].text != 'true':
            raise AssertionError(f'Color o anclaje incorrecto: {name}')
    return len(items)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--rojo', help='Ruta al ejecutable oficial de Rojo (opcional)')
    args = parser.parse_args()
    count = verify(FIXTURE)
    print(f'XML bien formado; {count} piezas y propiedades verificadas')
    if not args.rojo:
        print('Sin Rojo: no se comprobo la lectura de Roblox XML con otro programa.')
        return
    with tempfile.TemporaryDirectory(prefix='bloodstudio-rojo-') as tmp:
        folder = Path(tmp)
        (folder / 'model.rbxmx').write_bytes(FIXTURE.read_bytes())
        project = {'name':'BloodStudioVerification', 'tree':{'$className':'DataModel', 'Workspace':{'$className':'Workspace', 'BloodStudio':{'$path':'model.rbxmx'}}}}
        (folder / 'default.project.json').write_text(json.dumps(project), encoding='utf-8')
        subprocess.run([args.rojo, 'build', 'default.project.json', '--output', 'roundtrip.rbxlx'], cwd=folder, check=True)
        verify(folder / 'roundtrip.rbxlx')
        print('Rojo pudo leer y volver a escribir el modelo con sus propiedades')

if __name__ == '__main__':
    main()
