# Developer Track — D-* Test ID (Logic Track)

| ID | Layer | 요약 |
|----|-------|------|
| D-E01 | entity | ParsedInput / Measure invariants |
| D-E02 | entity | ConversionResult / Warning payload |
| D-C01 | control | ConvertWorkflow (Parser→Registry→Converter→Printer) |
| D-C02 | control | ValidationPipeline (FR-03~05) |
| D-B01 | boundary | Parser (FR-01) |
| D-B02 | boundary | Registry (NFR-01, EXT-01~02) |
| D-B03 | boundary | Converter (FR-02, FR-09) |
| D-B04 | boundary | Printer (FR-06~08, EXT-03) |
| D-B05 | boundary | Validator (FR-03~05) |
| D-B06 | boundary | CLI / argv (PRD §10) |

UI Track (`customer`): `tests/manifest.json` → `customer[].id` (FR-01 … EXT-03). 프로덕션 코드는 **루트만**.
