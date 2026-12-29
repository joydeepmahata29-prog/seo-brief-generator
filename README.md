# SEO Brief Generator

A small, dependency-free Python CLI that turns a keyword into a structured
SEO content brief — the kind of brief a content editor hands to a writer
before drafting starts.

It generates:

- Detected **search intent** (informational, commercial, transactional,
  navigational) from the keyword, with a manual override
- **Title tag** and **meta description** drafts
- A **heading outline** shaped by the intent
- **FAQ prompts** writers can answer for featured-snippet coverage
- **Internal linking** and **QA checklists** so every article ships with the
  same quality bar

## Usage

```bash
python3 seo_brief.py "best home security cameras" --audience "US homeowners"
python3 seo_brief.py "how to improve local seo" --audience "small business owners" --words 2000
python3 seo_brief.py "buy protein powder" --intent transactional --output brief.md
```

No dependencies. Python 3.10+.

## Example output

```markdown
# SEO Content Brief: Best Home Security Cameras

- **Primary keyword:** best home security cameras
- **Target audience:** US homeowners
- **Search intent:** commercial
- **Target word count:** 1500
- **Suggested URL slug:** /best-home-security-cameras/
...
```

## Tests

```bash
python3 -m unittest discover -s tests
```

## Contributing

Issues and pull requests are welcome. Good first contributions: new intent
patterns, outline templates for other content types (news, listicles,
tutorials), and translations of the checklist prompts.

## License

MIT — see [LICENSE](LICENSE).
