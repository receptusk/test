# Google Ads Copy Generator

Nástroj pro analýzu a generování nových textů Google Ads kampaní na základě silných a slabých stránek existujících textů.

## Funkce

- **Analýza existujících ads**: Automatická identifikace silných a slabých stránek
- **Generování nových textů**: Vytváření nových ads založených na best practices
- **Metriky kvality**: Hodnocení textů podle CTR, relevance, délky, CTA, emocí

## Instalace

```bash
pip install -r requirements.txt
```

## Použití

### 1. Příprava dat

Vytvořte JSON soubor s vašimi existujícími Google Ads texty:

```json
{
  "ads": [
    {
      "headline": "Váš nadpis",
      "description": "Popis reklamy",
      "ctr": 3.5,
      "conversions": 25
    }
  ]
}
```

### 2. Spuštění analýzy

```bash
python google_ads_generator.py analyze --input ads_data.json
```

### 3. Generování nových textů

```bash
python google_ads_generator.py generate --input ads_data.json --count 5
```

### 4. Kompletní workflow

```bash
python google_ads_generator.py full --input ads_data.json --output new_ads.json
```

## Výstup

Nástroj vytvoří:
- **Analýzu** silných a slabých stránek každého textu
- **Doporučení** pro zlepšení
- **Nové varianty** textů optimalizované pro lepší výkon

## Metriky analýzy

- **CTR (Click-Through Rate)**: Míra prokliků
- **Délka textu**: Optimální využití znaků
- **CTA (Call-to-Action)**: Přítomnost výzvy k akci
- **Klíčová slova**: Relevance a hustota
- **Emocionální apel**: Síla emocí v textu
- **Unique selling points**: Jedinečné výhody
