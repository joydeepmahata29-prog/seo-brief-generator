#!/usr/bin/env python3
"""Generate a structured SEO content brief from a keyword.

A small, dependency-free CLI for content editors and writers who need a
consistent brief before drafting: search intent, title/meta drafts, heading
outline, FAQ prompts, internal-linking checklist, and a QA pass.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass


INTENT_HINTS = {
    "transactional": ("buy", "price", "cost", "deal", "discount", "near me", "book", "order"),
    "commercial": ("best", "top", "review", "vs", "compare", "alternative", "pros and cons"),
    "navigational": ("login", "official", "website", "app", "download"),
}


@dataclass
class Brief:
    keyword: str
    audience: str
    intent: str
    word_count: int


def detect_intent(keyword: str) -> str:
    text = keyword.lower()
    for intent, hints in INTENT_HINTS.items():
        if any(hint in text for hint in hints):
            return intent
    return "informational"


def title_case(text: str) -> str:
    small = {"a", "an", "and", "for", "in", "of", "on", "the", "to", "vs", "with"}
    words = text.strip().split()
    return " ".join(
        word
        if (word.lower() in small and index) or word.isupper()
        else word.capitalize()
        for index, word in enumerate(words)
    )


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def meta_description(brief: Brief) -> str:
    keyword = brief.keyword.strip()
    text = (
        f"Learn about {keyword} in this practical guide for {brief.audience}. "
        "Key points, common mistakes, FAQs and next steps explained clearly."
    )
    return text[:157].rstrip() + ("..." if len(text) > 160 else "")


def heading_outline(brief: Brief) -> list[str]:
    topic = title_case(brief.keyword)
    if brief.intent == "transactional":
        return [
            f"What to Check Before Choosing {topic}",
            "Price Factors and What Affects Cost",
            "Step-by-Step: How to Get Started",
            "Common Mistakes to Avoid",
            "Frequently Asked Questions",
            "Final Recommendation",
        ]
    if brief.intent == "commercial":
        return [
            f"How We Compared {topic}",
            "Top Options at a Glance",
            "Detailed Breakdown: Pros, Cons and Best For",
            "Which Option Fits Your Needs?",
            "Frequently Asked Questions",
            "Final Verdict",
        ]
    return [
        f"What Is {topic}?",
        "Why It Matters",
        "How It Works: Step by Step",
        "Common Mistakes and How to Avoid Them",
        "Practical Tips for Beginners",
        "Frequently Asked Questions",
        "Conclusion",
    ]


def faq_prompts(brief: Brief) -> list[str]:
    topic = brief.keyword.strip()
    return [
        f"What is {topic} and who is it for?",
        f"How long does {topic} usually take?",
        f"What does {topic} cost?",
        f"What are the most common mistakes with {topic}?",
        f"Is {topic} worth it for {brief.audience}?",
    ]


def render_brief(brief: Brief) -> str:
    topic = title_case(brief.keyword)
    lines = [
        f"# SEO Content Brief: {topic}",
        "",
        f"- **Primary keyword:** {brief.keyword}",
        f"- **Target audience:** {brief.audience}",
        f"- **Search intent:** {brief.intent}",
        f"- **Target word count:** {brief.word_count}",
        f"- **Suggested URL slug:** /{slugify(brief.keyword)}/",
        "",
        "## Title tag draft",
        f"{topic}: A Practical Guide for {title_case(brief.audience)}",
        "",
        "## Meta description draft",
        meta_description(brief),
        "",
        "## Heading outline",
    ]
    lines.extend(f"- H2: {heading}" for heading in heading_outline(brief))
    lines.extend(["", "## FAQ prompts"])
    lines.extend(f"- {question}" for question in faq_prompts(brief))
    lines.extend(
        [
            "",
            "## Internal linking checklist",
            "- Link to one pillar/guide page on the same topic cluster.",
            "- Link to two supporting articles that answer sub-questions.",
            "- Use descriptive anchor text; avoid repeating the exact keyword.",
            "- Add one contextual link from an older relevant article back to this page.",
            "",
            "## QA checklist",
            "- Primary keyword appears naturally in title, intro and one H2.",
            "- Every claim has a source or is clearly framed as experience/opinion.",
            "- Images have descriptive alt text and compressed file sizes.",
            "- Meta title and description fit search-result limits.",
            "- One clear call to action matched to the search intent.",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate an SEO content brief.")
    parser.add_argument("keyword", help="Primary keyword or topic")
    parser.add_argument("--audience", default="beginners", help="Target audience")
    parser.add_argument(
        "--intent",
        choices=["informational", "commercial", "transactional", "navigational"],
        help="Search intent (auto-detected from the keyword if omitted)",
    )
    parser.add_argument("--words", type=int, default=1500, help="Target word count")
    parser.add_argument("--output", help="Write the brief to this file instead of stdout")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.words <= 0:
        print("error: --words must be a positive number", file=sys.stderr)
        return 2
    brief = Brief(
        keyword=args.keyword,
        audience=args.audience,
        intent=args.intent or detect_intent(args.keyword),
        word_count=args.words,
    )
    output = render_brief(brief)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(output)
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
