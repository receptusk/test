# Průvodce použitím

## Rychlý start

### 1. Analýza existujících ads

Analyzuje vaše současné Google Ads texty a identifikuje jejich silné a slabé stránky:

```bash
python google_ads_generator.py analyze --input example_ads.json
```

**Výstup:**
- CTR a metriky výkonu
- Silné stránky každého textu
- Slabé stránky a problémy
- Konkrétní doporučení pro zlepšení

### 2. Generování nových variant

Vytvoří nové ads optimalizované podle best practices:

```bash
python google_ads_generator.py generate --input example_ads.json --count 10
```

**Výstup:**
- 10 nových variant textů
- Založené na analýze úspěšných ads
- Optimalizované pro CTR a konverze

### 3. Kompletní workflow (analýza + generování)

```bash
python google_ads_generator.py full --input example_ads.json --output results.json
```

**Výstup:**
- Kompletní analýza
- Nově vygenerované texty
- Vše uloženo do JSON souboru

## Formát vstupních dat

```json
{
  "ads": [
    {
      "headline": "Nadpis reklamy (max 30 znaků)",
      "description": "Popis reklamy s detaily a CTA (max 90 znaků)",
      "ctr": 3.5,
      "conversions": 25
    }
  ]
}
```

### Vysvětlení polí:

- **headline**: Hlavní nadpis reklamy (Google Ads limit: 30 znaků)
- **description**: Popisný text (Google Ads limit: 90 znaků)
- **ctr**: Click-through rate v procentech (např. 3.5 = 3.5%)
- **conversions**: Počet konverzí z této reklamy

## Co nástroj analyzuje

### ✅ Silné stránky:

- Vysoký CTR (> 3%)
- Přítomnost výzvy k akci (CTA)
- Silný emocionální apel
- Optimální využití znaků
- Čísla a statistiky
- Konkrétní benefity

### ⚠️ Slabé stránky:

- Nízký CTR (< 2%)
- Chybějící CTA
- Slabý emocionální apel
- Příliš krátké texty
- Chybějící čísla/fakta
- Vague nebo obecné formulace

### 💡 Doporučení:

Pro každou identifikovanou slabinu nástroj navrhuje konkrétní zlepšení.

## Příklady použití

### Příklad 1: Analýza kampaně e-shopu

```bash
python google_ads_generator.py analyze --input eshop_ads.json
```

### Příklad 2: Vytvoření 20 variant pro A/B testing

```bash
python google_ads_generator.py generate --input eshop_ads.json --count 20 --output ab_test_variants.json
```

### Příklad 3: Kompletní audit a návrhy

```bash
python google_ads_generator.py full --input campaign_q4.json --output audit_q4_results.json
```

## Tipy pro nejlepší výsledky

1. **Vstupní data**: Čím více ads poskytnete, tím přesnější bude analýza best practices
2. **CTR data**: Aktuální CTR pomůže identifikovat, co funguje
3. **Konverze**: Data o konverzích pomohou rozlišit kvalitní a nekvalitní kliknutí
4. **Diverzita**: Zahrňte různé typy ads (s různými přístupy) pro lepší porovnání

## Metriky kvality

Nástroj hodnotí tyto aspekty:

| Metrika | Popis | Optimální hodnota |
|---------|-------|-------------------|
| Headline Length | Využití znaků v nadpisu | 80-100% (24-30 znaků) |
| Description Length | Využití znaků v popisu | 80-100% (72-90 znaků) |
| CTA Strength | Síla výzvy k akci | Silné nebo Střední |
| Emotional Appeal | Emocionální působení | > 0.3 |
| Urgency Level | Úroveň naléhavosti | Střední nebo Vysoká |
| Keyword Density | Hustota klíčových slov | > 0.2 |

## Přizpůsobení pro vaše potřeby

### Úprava CTA klíčových slov

V souboru `google_ads_generator.py` upravte:

```python
CTA_KEYWORDS = [
    'koupit', 'objednat', 'získat', ...
    # Přidejte vaše specifická slova
]
```

### Úprava emocionálních slov

```python
EMOTIONAL_WORDS = [
    'skvělý', 'nejlepší', ...
    # Přidejte slova relevantní pro vaše odvětví
]
```

## Řešení problémů

### "Soubor nenalezen"
Zkontrolujte cestu k souboru a ujistěte se, že existuje.

### "Neplatný JSON formát"
Validujte JSON pomocí online nástrojů jako jsonlint.com

### "Žádné ads k analýze"
Ujistěte se, že JSON obsahuje pole "ads" s daty

## Další kroky

Po vygenerování nových variant:

1. **Otestujte**: Vytvořte A/B testy s novými variantami
2. **Měřte**: Sledujte CTR a konverze
3. **Iterujte**: Spusťte nástroj znovu s novými daty
4. **Optimalizujte**: Použijte poznatky pro kontinuální zlepšování
