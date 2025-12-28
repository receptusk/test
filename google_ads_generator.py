#!/usr/bin/env python3
"""
Google Ads Copy Generator
Analýza a generování textů Google Ads na základě silných/slabých stránek
"""

import json
import re
import argparse
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
from collections import Counter


@dataclass
class AdAnalysis:
    """Analýza jednotlivého Google Ads textu"""
    headline: str
    description: str
    ctr: float
    conversions: int

    # Metriky kvality
    headline_length_score: float
    description_length_score: float
    has_cta: bool
    cta_strength: str
    emotional_appeal: float
    keyword_density: float
    urgency_level: str

    # Identifikované prvky
    strengths: List[str]
    weaknesses: List[str]
    recommendations: List[str]


class GoogleAdsAnalyzer:
    """Analyzátor Google Ads textů"""

    # Optimální délky pro Google Ads
    HEADLINE_MAX = 30
    DESCRIPTION_MAX = 90

    # CTA klíčová slova
    CTA_KEYWORDS = [
        'koupit', 'objednat', 'získat', 'zkusit', 'registrovat', 'stáhnout',
        'rezervovat', 'kontaktovat', 'domluvit', 'zjistit', 'objevit',
        'buy', 'order', 'get', 'try', 'register', 'download', 'book', 'contact'
    ]

    # Slova vytvářející naléhavost
    URGENCY_WORDS = [
        'dnes', 'nyní', 'teď', 'okamžitě', 'limitovaný', 'poslední', 'exkluzivní',
        'today', 'now', 'limited', 'last', 'exclusive', 'hurry'
    ]

    # Emocionální slova
    EMOTIONAL_WORDS = [
        'skvělý', 'nejlepší', 'garantovaný', 'bezpečný', 'důvěryhodný', 'rychlý',
        'great', 'best', 'guaranteed', 'safe', 'trusted', 'fast', 'amazing'
    ]

    def analyze_ad(self, ad_data: Dict[str, Any]) -> AdAnalysis:
        """Analyzuje jeden Google Ads text"""
        headline = ad_data.get('headline', '')
        description = ad_data.get('description', '')
        ctr = ad_data.get('ctr', 0.0)
        conversions = ad_data.get('conversions', 0)

        # Základní metriky
        headline_score = self._score_length(len(headline), self.HEADLINE_MAX)
        description_score = self._score_length(len(description), self.DESCRIPTION_MAX)

        # CTA analýza
        has_cta = self._has_cta(description)
        cta_strength = self._analyze_cta_strength(description)

        # Další metriky
        emotional_score = self._calculate_emotional_appeal(headline + ' ' + description)
        keyword_density = self._calculate_keyword_density(description)
        urgency = self._analyze_urgency(headline + ' ' + description)

        # Identifikace silných a slabých stránek
        strengths = self._identify_strengths(
            headline, description, ctr, has_cta, emotional_score, headline_score
        )
        weaknesses = self._identify_weaknesses(
            headline, description, ctr, has_cta, emotional_score, headline_score
        )
        recommendations = self._generate_recommendations(weaknesses)

        return AdAnalysis(
            headline=headline,
            description=description,
            ctr=ctr,
            conversions=conversions,
            headline_length_score=headline_score,
            description_length_score=description_score,
            has_cta=has_cta,
            cta_strength=cta_strength,
            emotional_appeal=emotional_score,
            keyword_density=keyword_density,
            urgency_level=urgency,
            strengths=strengths,
            weaknesses=weaknesses,
            recommendations=recommendations
        )

    def _score_length(self, length: int, max_length: int) -> float:
        """Hodnotí využití dostupných znaků (0-1)"""
        if length == 0:
            return 0.0
        if length > max_length:
            return 0.5  # Přesáhnutí limitu
        # Optimální je využití 80-100% znaků
        usage = length / max_length
        if usage >= 0.8:
            return 1.0
        return usage

    def _has_cta(self, text: str) -> bool:
        """Zjišťuje přítomnost Call-to-Action"""
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.CTA_KEYWORDS)

    def _analyze_cta_strength(self, text: str) -> str:
        """Hodnotí sílu CTA"""
        text_lower = text.lower()
        cta_count = sum(1 for keyword in self.CTA_KEYWORDS if keyword in text_lower)

        if cta_count == 0:
            return "žádné"
        elif cta_count == 1:
            return "slabé"
        elif cta_count == 2:
            return "střední"
        else:
            return "silné"

    def _calculate_emotional_appeal(self, text: str) -> float:
        """Vypočítá emocionální apel (0-1)"""
        text_lower = text.lower()
        words = text_lower.split()
        if not words:
            return 0.0

        emotional_count = sum(1 for word in words if any(em in word for em in self.EMOTIONAL_WORDS))
        return min(emotional_count / len(words) * 5, 1.0)  # Normalizováno

    def _calculate_keyword_density(self, text: str) -> float:
        """Vypočítá hustotu klíčových slov"""
        words = re.findall(r'\w+', text.lower())
        if len(words) < 3:
            return 0.0

        # Počítáme opakující se slova (kromě stop words)
        stop_words = {'a', 'an', 'the', 'is', 'are', 'was', 'were', 'na', 'v', 've', 'a', 'z'}
        meaningful_words = [w for w in words if w not in stop_words and len(w) > 2]

        if not meaningful_words:
            return 0.0

        word_counts = Counter(meaningful_words)
        repeated = sum(1 for count in word_counts.values() if count > 1)
        return repeated / len(set(meaningful_words))

    def _analyze_urgency(self, text: str) -> str:
        """Analyzuje úroveň naléhavosti"""
        text_lower = text.lower()
        urgency_count = sum(1 for word in self.URGENCY_WORDS if word in text_lower)

        if urgency_count >= 2:
            return "vysoká"
        elif urgency_count == 1:
            return "střední"
        else:
            return "nízká"

    def _identify_strengths(self, headline: str, description: str, ctr: float,
                           has_cta: bool, emotional_score: float, headline_score: float) -> List[str]:
        """Identifikuje silné stránky reklamy"""
        strengths = []

        if ctr > 3.0:
            strengths.append(f"Vysoký CTR ({ctr}%) - text efektivně přitahuje pozornost")

        if has_cta:
            strengths.append("Obsahuje jasnou výzvu k akci (CTA)")

        if emotional_score > 0.3:
            strengths.append("Silný emocionální apel")

        if headline_score >= 0.8:
            strengths.append("Nadpis dobře využívá dostupné znaky")

        if len(description) > 70:
            strengths.append("Popis poskytuje dostatek informací")

        # Kontrola čísel v textu (často zvyšují CTR)
        if re.search(r'\d+', headline + description):
            strengths.append("Obsahuje čísla/statistiky (zvyšuje důvěryhodnost)")

        return strengths if strengths else ["Text má potenciál pro zlepšení"]

    def _identify_weaknesses(self, headline: str, description: str, ctr: float,
                            has_cta: bool, emotional_score: float, headline_score: float) -> List[str]:
        """Identifikuje slabé stránky reklamy"""
        weaknesses = []

        if ctr < 2.0:
            weaknesses.append(f"Nízký CTR ({ctr}%) - text nepřitahuje dostatečnou pozornost")

        if not has_cta:
            weaknesses.append("Chybí jasná výzva k akci")

        if emotional_score < 0.2:
            weaknesses.append("Slabý emocionální apel - přidejte silnější slova")

        if len(headline) < 20:
            weaknesses.append(f"Krátký nadpis ({len(headline)} znaků) - nevyužívá plný potenciál")

        if len(description) < 60:
            weaknesses.append(f"Krátký popis ({len(description)} znaků) - poskytněte více detailů")

        if not re.search(r'\d+', headline + description):
            weaknesses.append("Chybí čísla/statistiky - zvažte jejich přidání")

        return weaknesses if weaknesses else []

    def _generate_recommendations(self, weaknesses: List[str]) -> List[str]:
        """Generuje doporučení na základě slabých stránek"""
        recommendations = []

        for weakness in weaknesses:
            if "CTR" in weakness:
                recommendations.append("Použijte silnější nadpis s konkrétní hodnotovou nabídkou")
            elif "výzva k akci" in weakness.lower():
                recommendations.append("Přidejte jasnou CTA: 'Objednejte nyní', 'Zkuste zdarma', atd.")
            elif "emocionální" in weakness.lower():
                recommendations.append("Zahrňte slova jako: nejlepší, garantovaný, důvěryhodný, rychlý")
            elif "nadpis" in weakness.lower():
                recommendations.append("Rozšiřte nadpis o klíčové výhody nebo USP")
            elif "popis" in weakness.lower():
                recommendations.append("Rozšiřte popis o konkrétní benefity a detaily nabídky")
            elif "čísla" in weakness.lower():
                recommendations.append("Přidejte konkrétní čísla: slevy, statistiky, počty spokojených zákazníků")

        return recommendations


class GoogleAdsCopyGenerator:
    """Generátor nových Google Ads textů"""

    def __init__(self, analyzer: GoogleAdsAnalyzer):
        self.analyzer = analyzer

    def generate_variations(self, existing_ads: List[Dict[str, Any]], count: int = 5) -> List[Dict[str, str]]:
        """Generuje nové varianty na základě analýzy existujících ads"""
        # Analyzujeme všechny existující ads
        analyses = [self.analyzer.analyze_ad(ad) for ad in existing_ads]

        # Najdeme nejlepší vzory
        best_practices = self._extract_best_practices(analyses)

        # Generujeme nové varianty
        new_ads = []
        for i in range(count):
            new_ad = self._generate_single_ad(best_practices, i)
            new_ads.append(new_ad)

        return new_ads

    def _extract_best_practices(self, analyses: List[AdAnalysis]) -> Dict[str, Any]:
        """Extrahuje best practices z úspěšných ads"""
        # Seřadíme podle CTR
        sorted_by_ctr = sorted(analyses, key=lambda x: x.ctr, reverse=True)

        best_practices = {
            'avg_headline_length': sum(len(a.headline) for a in analyses) / len(analyses),
            'avg_description_length': sum(len(a.description) for a in analyses) / len(analyses),
            'should_have_cta': sum(1 for a in analyses if a.has_cta) / len(analyses) > 0.5,
            'high_ctr_patterns': self._find_common_patterns([a for a in sorted_by_ctr[:3]]),
            'emotional_words': self._extract_emotional_words(sorted_by_ctr[:3]),
            'common_ctas': self._extract_ctas(analyses)
        }

        return best_practices

    def _find_common_patterns(self, top_ads: List[AdAnalysis]) -> List[str]:
        """Najde společné vzory v top performing ads"""
        patterns = []

        # Kontrola strukturálních vzorů
        headlines = [ad.headline for ad in top_ads]

        if all('|' in h or '-' in h for h in headlines):
            patterns.append("separátor v nadpisu")

        if all(ad.urgency_level in ['vysoká', 'střední'] for ad in top_ads):
            patterns.append("naléhavost")

        if sum(1 for ad in top_ads if ad.has_cta) >= 2:
            patterns.append("silná CTA")

        return patterns

    def _extract_emotional_words(self, top_ads: List[AdAnalysis]) -> List[str]:
        """Extrahuje emocionální slova z top ads"""
        words = []
        for ad in top_ads:
            text = (ad.headline + ' ' + ad.description).lower()
            for em_word in self.analyzer.EMOTIONAL_WORDS:
                if em_word in text and em_word not in words:
                    words.append(em_word)
        return words[:5]  # Top 5

    def _extract_ctas(self, analyses: List[AdAnalysis]) -> List[str]:
        """Extrahuje nejčastější CTAs"""
        ctas = []
        for ad in analyses:
            text = ad.description.lower()
            for cta in self.analyzer.CTA_KEYWORDS:
                if cta in text and cta not in ctas:
                    ctas.append(cta)
        return ctas[:3]

    def _generate_single_ad(self, best_practices: Dict[str, Any], variant_num: int) -> Dict[str, str]:
        """Generuje jednu variantu reklamy"""

        # Vzorové šablony založené na best practices
        headline_templates = [
            "{emotional} {product} | {benefit}",
            "{benefit} - {urgency}",
            "{product}: {emotional} {benefit}",
            "{urgency} {emotional} {product}",
            "Získejte {benefit} | {product}"
        ]

        description_templates = [
            "{benefit}. {cta} ještě dnes a {additional_benefit}. {urgency_phrase}!",
            "{emotional} {product} s {benefit}. {cta} nyní a získejte {additional_benefit}.",
            "{urgency_phrase}! {product} s {benefit}. {cta} a {additional_benefit}.",
            "{product}: {benefit}. {cta} teď a ušetřete. {urgency_phrase}!"
        ]

        # Vzorová data pro generování
        emotional_word = best_practices['emotional_words'][variant_num % len(best_practices['emotional_words'])] if best_practices['emotional_words'] else 'skvělý'

        # Generování nadpisu
        headline = headline_templates[variant_num % len(headline_templates)].format(
            emotional=emotional_word.capitalize(),
            product="Váš produkt",
            benefit="Výhoda 1",
            urgency="Limitovaná nabídka"
        )[:30]  # Ořez na max délku

        # Generování popisu
        cta = best_practices['common_ctas'][0].capitalize() if best_practices['common_ctas'] else 'Objednejte'

        description = description_templates[variant_num % len(description_templates)].format(
            emotional=emotional_word,
            product="produkt/službu",
            benefit="garantovanou kvalitou",
            cta=cta,
            additional_benefit="exkluzivní slevu 20%",
            urgency_phrase="Pouze dnes"
        )[:90]  # Ořez na max délku

        return {
            "headline": headline,
            "description": description,
            "variant": variant_num + 1,
            "based_on": "best_practices_analysis"
        }


def main():
    """Hlavní funkce"""
    parser = argparse.ArgumentParser(description='Google Ads Copy Generator')
    parser.add_argument('command', choices=['analyze', 'generate', 'full'],
                       help='Příkaz: analyze (analýza), generate (generování), full (oboje)')
    parser.add_argument('--input', '-i', required=True, help='Vstupní JSON soubor s ads daty')
    parser.add_argument('--output', '-o', help='Výstupní JSON soubor')
    parser.add_argument('--count', '-c', type=int, default=5, help='Počet nových variant k vygenerování')

    args = parser.parse_args()

    # Načtení vstupních dat
    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            data = json.load(f)
        ads = data.get('ads', [])
    except FileNotFoundError:
        print(f"❌ Soubor {args.input} nenalezen!")
        return
    except json.JSONDecodeError:
        print(f"❌ Neplatný JSON formát v souboru {args.input}!")
        return

    if not ads:
        print("❌ Žádné ads k analýze!")
        return

    # Inicializace
    analyzer = GoogleAdsAnalyzer()
    generator = GoogleAdsCopyGenerator(analyzer)

    results = {}

    # Analýza
    if args.command in ['analyze', 'full']:
        print(f"\n📊 Analýza {len(ads)} Google Ads textů...\n")
        print("=" * 80)

        analyses = []
        for i, ad in enumerate(ads, 1):
            analysis = analyzer.analyze_ad(ad)
            analyses.append(asdict(analysis))

            print(f"\n🔍 AD #{i}")
            print(f"Nadpis: {analysis.headline}")
            print(f"Popis: {analysis.description}")
            print(f"CTR: {analysis.ctr}% | Konverze: {analysis.conversions}")
            print(f"\n✅ Silné stránky:")
            for strength in analysis.strengths:
                print(f"  • {strength}")

            if analysis.weaknesses:
                print(f"\n⚠️  Slabé stránky:")
                for weakness in analysis.weaknesses:
                    print(f"  • {weakness}")

            if analysis.recommendations:
                print(f"\n💡 Doporučení:")
                for rec in analysis.recommendations:
                    print(f"  • {rec}")

            print("-" * 80)

        results['analyses'] = analyses

    # Generování
    if args.command in ['generate', 'full']:
        print(f"\n🎨 Generování {args.count} nových variant...\n")
        print("=" * 80)

        new_ads = generator.generate_variations(ads, args.count)

        for i, ad in enumerate(new_ads, 1):
            print(f"\n✨ NOVÁ VARIANTA #{i}")
            print(f"Nadpis: {ad['headline']}")
            print(f"Popis: {ad['description']}")
            print("-" * 80)

        results['generated_ads'] = new_ads

    # Uložení výstupu
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\n💾 Výsledky uloženy do: {args.output}")

    print("\n✅ Hotovo!")


if __name__ == '__main__':
    main()
