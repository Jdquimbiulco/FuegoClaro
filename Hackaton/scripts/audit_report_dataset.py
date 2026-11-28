"""Audita, sin modificar, las cifras del informe con la biblioteca estándar."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    dataset = root / 'data/processed/detections.csv'
    manifest = json.loads((root / 'data/processed/manifest.json').read_text())
    sensors, months, days, provinces = (Counter() for _ in range(4))
    with dataset.open(newline='', encoding='utf-8') as source:
        for row in csv.DictReader(source):
            sensors[row['sensor']] += 1
            days[row['acq_date_local']] += 1
            months[row['acq_date_local'][:7]] += 1
            provinces[row['province']] += 1
    with dataset.open('rb') as source:
        digest = hashlib.file_digest(source, 'sha256').hexdigest()
    period = {'start': min(days), 'end': max(days)} if days else None
    checks = {
        'rows': sum(sensors.values()) == manifest['records']['final'],
        'by_sensor': dict(sensors) == manifest['records']['by_sensor'],
        'sha256': digest == manifest['file']['sha256'],
        'date_range': period == manifest['date_range'],
        'bytes': dataset.stat().st_size == manifest['file']['bytes'],
    }
    print(json.dumps({
        'dataset_version': manifest['dataset_version'], 'checks': checks,
        'total': sum(sensors.values()), 'by_sensor': dict(sensors),
        'date_range': period, 'sha256': digest,
        'top_months': months.most_common(5), 'top_days': days.most_common(5),
        'top_provinces': provinces.most_common(5),
    }, ensure_ascii=False, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == '__main__':
    raise SystemExit(main())
