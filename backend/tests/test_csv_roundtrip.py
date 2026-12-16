import codecs
import csv
import io

import pytest

from app.services.exports import (
    DISCOVERY_AUDIT_HEADERS,
    TRACKER_HEADERS,
    export_applications_csv,
    export_discovery_csv,
)


@pytest.mark.parametrize(
    ('exporter', 'headers'),
    [
        (export_applications_csv, TRACKER_HEADERS),
        (export_discovery_csv, DISCOVERY_AUDIT_HEADERS),
    ],
    ids=['applications', 'discovery'],
)
def test_csv_unicode_quoted_fields_roundtrip(exporter, headers):
    row = [f'fictional-{i}' for i in range(len(headers))]
    employer = headers.index('Actual Employer')
    row[employer] = 'شركة خيالية, "قسم البحث"\nفرع ثانٍ'
    row[employer + 1] = 'fictional-neighbor'

    exported = exporter([row])

    assert exported.startswith(codecs.BOM_UTF8)
    assert list(csv.reader(io.StringIO(exported.decode('utf-8-sig'), newline=''))) == [headers, row]
