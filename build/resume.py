"""Builds assets/Andy_Shaw_Resume.pdf from the master resume doc's product management recipe (Dec 2026).

The contact email comes from PORTFOLIO_EMAIL so it isn't stored in this script.
Run: PORTFOLIO_EMAIL=you@example.com python3 build/resume.py
"""
import asyncio
import html
import os
import sys

from playwright.async_api import async_playwright

EMAIL = os.environ.get("PORTFOLIO_EMAIL", "").strip()
if not EMAIL:
    sys.exit("Set PORTFOLIO_EMAIL to the contact address for the resume, then rerun.")
OUT = os.environ.get("OUT_DIR") or os.path.join(os.path.dirname(__file__), "..")

SUMMARY = ("Wants to shape where a product goes, and has done it from the research side. "
           "At Meta Reality Labs, ran 300+ participant sessions for AR/VR and smart glasses, and contributed to research that moved features into product development. "
           "Co-founded kndi, a ~560-user iOS app, and reshaped its onboarding with a 251-user cohort study. "
           "Looking for product, program, or UX research roles.")

# Experience order follows the master doc's product management recipe: Meta, kndi, URI, Gopuff.
JOBS = [
    ("Human Subjects Research Assistant II (UX research, audio)", "Meta Reality Labs (contract via H10)", "Redmond, WA", "May 2024 - Nov 2026", [
        "Owned the team's UX work by month 4 and ran 300+ participant sessions across 30+ audio study designs.",
        "Contributed to research reports for product and design teams. Findings from several moved features from prototyping into product development, and one informed onboarding in the Meta AI app for smart glasses.",
        "Made the case for collecting data at 3 real venue types (cafe, bar, restaurant) instead of only office labs, showing the overfitting risk and splitting the cost across research programs.",
        "Built 4 internal AI automations, including a knowledge chatbot that took routine equipment questions off the team and a digest that ended manual meeting notes.",
        "Created a self-serve dashboard and recruitment funnel analysis from past study data to forecast data collection.",
    ]),
    ("Co-founder, Product Manager, and Developer", "kndi (kndi.app), iOS app for festival crews", "Volunteer team of 6", "Apr 2026 - Present", [
        "Reshaped onboarding after a 251-signup cohort study found day-0 group joiners return in week 1 at 44% vs 15%.",
        "Shipped kndi to ~560 registered users with a 4.9-star App Store rating, writing 72% of all commits with AI coding tools.",
        "Drove the React Native rebuild that made kndi run on Android as well as iOS, keeping parity across ~40 feature areas.",
        "Prioritized a full-stack audit that confirmed 214 issues and fixed 172, including 5 database functions open to anyone.",
    ]),
    ("UX Moderator (6-month contract)", "User Research International", "Redmond, WA", "Nov 2023 - May 2024", [
        "Moderated 80+ in-person usability studies, interviews, and benchmarks on prototype electronics in 6 months.",
        "Synthesized session data into stakeholder reports for major tech clients with prioritized UX recommendations.",
        "Led interviews independently, with findings going straight to the in-house UX researcher for client insights.",
    ]),
    ("UX Research Intern", "Gopuff", "Remote", "Jun 2022 - Aug 2022", [
        "Conducted discovery research on Save For Later through 6 combined interview and usability sessions. The team projected about $16M in annual revenue from reduced cart abandonment.",
        "Guided how bundles look and work in the Gopuff app through 6 interviews and 6 concept tests. Most of the 6 recommendations were live by August 2023.",
        "Benchmarked Gopuff's product page against 12 competitors and category leaders using Baymard Institute research. The redesigned page went live in August 2023.",
    ]),
]

EDUCATION = [
    "B.S. Human Centered Design &amp; Engineering (Human-Computer Interaction option), Minor in Mathematics",
    "Cum Laude  ·  GPA 3.88  ·  Dean's List, 8 quarters",
    "Coursework: Intro to Artificial Intelligence, Data Structures &amp; Algorithms, Intro to Data Visualization, Intro to User Research, UX Prototyping, Senior Capstone",
]

SKILLS = [
    ("Research", "Mixed methods, Qualitative interviewing, Usability testing, Survey and screener design, Statistical analysis"),
    ("AI", "AI coding tools (Claude Code), AI agent automation, AI chatbots, LLM document parsing, Gemini"),
    ("Technical", "R, Python, SQL, JavaScript, Java, HTML/CSS, React Native, Expo, Supabase, Postgres, PostHog, Git, Swift"),
    ("Design", "Figma, Wireframes, User flows, Information architecture, Prototyping"),
    ("Tools", "Qualtrics, Prolific, Ethn.io, Dscout, Figma, Microsoft 365 (Excel, SharePoint), Google Workspace"),
]


def esc(t):
    return html.escape(t, quote=False).replace("&amp;amp;", "&amp;")


def job(title, org, loc, dates, bullets):
    lis = "".join(f"<li>{esc(b)}</li>" for b in bullets)
    return (f'<div class="job"><div class="row"><b>{esc(title)}</b><span>{esc(dates)}</span></div>'
            f'<div class="sub">{esc(org)}  ·  {esc(loc)}</div><ul>{lis}</ul></div>')


def link(text, href):
    return f'<a href="{href}">{text}</a>'


def page():
    contact = "  ·  ".join([
        "Lynnwood, WA", "(206) 618-3862",
        link(html.escape(EMAIL), "mailto:" + html.escape(EMAIL)),
        link("linkedin.com/in/andyjshaw000", "https://www.linkedin.com/in/andyjshaw000"),
        link("andyjshaw000.github.io/portfolio", "https://andyjshaw000.github.io/portfolio/"),
    ])
    jobs = "".join(job(*j) for j in JOBS).replace(
        "kndi (kndi.app)", 'kndi (<a href="https://kndi.app">kndi.app</a>)')
    edu = "".join(f'<div>{e}</div>' for e in EDUCATION)
    skills = "".join(f"<div><b>{k}:</b> {esc(v)}</div>" for k, v in SKILLS)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: Letter; margin: 0.5in 0.625in; }}
body {{ font-family: Carlito, Calibri, sans-serif; font-size: 10.5pt; line-height: 1.2; color: #111; margin: 0; }}
h1 {{ font-size: 16pt; margin: 0 0 2px; text-align: center; }}
.contact {{ text-align: center; color: #595959; font-size: 9.5pt; }}
h2 {{ font-size: 11pt; letter-spacing: .6px; color: #1F3864; border-bottom: 1px solid #1F3864; margin: 10px 0 3px; padding-bottom: 1px; }}
.row {{ display: flex; justify-content: space-between; }}
.row span {{ color: #595959; }}
.sub {{ font-style: italic; color: #595959; }}
.job {{ margin-bottom: 6px; }}
ul {{ margin: 1px 0 0; padding-left: 15px; }}
li {{ margin: 0; }}
a {{ color: inherit; text-decoration: none; }}
</style></head><body>
<h1>Andy Shaw</h1>
<div class="contact">{contact}</div>
<h2>SUMMARY</h2><div>{esc(SUMMARY)}</div>
<h2>EXPERIENCE</h2>{jobs}
<h2>EDUCATION</h2><div class="row"><b>University of Washington</b><span>June 2023</span></div><div class="sub">Seattle, WA</div>{edu}
<h2>SKILLS</h2>{skills}
</body></html>"""


async def main():
    out = os.path.join(OUT, "assets", "Andy_Shaw_Resume.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.set_content(page(), wait_until="load")
        await pg.pdf(path=out, format="Letter", print_background=True, prefer_css_page_size=True)
        await b.close()
    print("wrote", out)


if __name__ == "__main__":
    asyncio.run(main())
