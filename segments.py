from xml.etree import ElementTree as ET
from pathlib import Path
from sys import argv

def intervals(path):
    for segment in ET.parse(path).findall('.//{*}trkseg'):
        fixes = segment.findall('{*}trkpt')
        if fixes:
            yield len(fixes), fixes[0].findtext('{*}time'), fixes[-1].findtext('{*}time')

if __name__ == '__main__':
    for source in argv[1:] or ['walk.gpx']:
        for count, first, last in intervals(Path(source)):
            print(source, count, first, last)

