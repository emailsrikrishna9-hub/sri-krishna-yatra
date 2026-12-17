"""All published copy for the Founder's Office portfolio, in RAC order (Result, Action, Context).
Keep every figure in line with the current resume. Change a result or add a proof asset here, then rebuild.
No em dashes: scripts/validate_world.py rejects them."""

LINKS = dict(
    email="sri.krishna2028@mastersunion.org",
    linkedin="https://www.linkedin.com/in/sri-krishna9/",
    github="https://github.com/emailsrikrishna9-hub",
    ph_profile="https://www.producthunt.com/@sri_krishna12",
    ph_product="https://www.producthunt.com/products/resumefit-3",
    rf_live="https://resumefit-xrme.onrender.com/",
    unstop="https://unstop.com/college-fests/caseunion-40-masters-union-school-of-business-519098",
    site="https://taakkrishna.in/",
)

HERO = dict(
    kicker="Sri Krishna Taak · Masters' Union, Gurugram",
    h1="I start things and get people to show up.",
    sub="Looking for a founder's office, consulting or strategy role. I can start now.",
    entries=[
        dict(go=6, n="1st of 3,097", k="in a national logo contest"),
        dict(go=7, n="659", k="colleges at CaseUnion"),
        dict(go=3, exp=2, n="15 years", k="of data at NITI Aayog"),
    ],
    photos=[
        dict(go=4, src="assets/img/hbs-harvard-business-school.jpg", pos="50% 38%", cap="Harvard, HPAIR 2025",
             alt="Sri Krishna Taak standing behind the Harvard Business School sign"),
        dict(go=3, src="assets/work/iccg5-podium.jpg", pos="0% 44%", cap="Speaking at IIM Ahmedabad",
             alt="Sri Krishna Taak speaking at the podium of the ICCG 5 conference at IIM Ahmedabad, January 2025"),
        dict(go=4, exp=1, src="assets/work/jagriti-train.jpg", pos="50% 12%", cap="On Jagriti Yatra",
             alt="Sri Krishna Taak holding the Indian flag beside the Jagriti Yatra train"),
    ],
    start=dict(go=1, label="Start in Cairo"),
    all=dict(go=8, label="See all my work"),
)

# The board of all work at the last stop: (logo or "", name, what I did, year, stop it links to).
ALLWORK = dict(
    title="The work, at a glance",
    note="Travelled all 28 states of India",
    also=("rotaract", "tie"),
    groups=[
        ("Built", [
            ("", "ResumeFit", "Built and launched a r\u00e9sum\u00e9 tool", "2026", 5),
            ("", "Saathi", "1st Prize, Tetr LaunchLab (prototype)", "2026", 6),
            ("", "Soft Launch", "Co-built commerce operation, \u20b91 lakh+ team revenue", "Venture", 4),
        ]),
        ("Led and organised", [
            ("mu", "CaseUnion 4.0", "4,800+ registrations from 659 colleges", "2026", 7),
            ("mu", "Careers Club", "35+ events, 4,000+ participants across 13 clubs", "2026", 7),
            ("ted", "TEDxIIS", "First TEDx at the institute, 250+ attendees", "2023", 2),
            ("iitgn", "Prompt2Profit", "Co-hosted hackathons at IIT Gandhinagar, NIT Warangal, SVNIT", "2026", 4),
            ("aiesec", "AIESEC", "10+ exchange approvals, Best Team Leader", "2023 to 24", 2),
            ("iis", "Kashmir Festival", "Led 30 students", "Gandhinagar", 2),
        ]),
        ("Government, field and research", [
            ("telangana", "Collector's Office", "Rollout of a \u20b912,000 crore welfare scheme", "2023", 2),
            ("sristi", "Shodh Yatra", "Core organiser: 140 km through 12 villages", "2024", 3),
            ("iima", "ICCG 5, IIM Ahmedabad", "Presented Shodh Yatra learnings", "2025", 3),
            ("akshaya", "Akshaya Patra", "Verified 700+ assets worth \u20b920+ crore", "2024", 3),
            ("niti", "NITI Aayog", "Policy research on pulse-market volatility", "2024", 3),
        ]),
        ("Global and recognition", [
            ("icon", "Icon Creations, Cairo", "Top-performing intern", "2023", 1),
            ("harvard", "HPAIR, Harvard", "Won Round 1 of the Impact Challenge", "2025", 4),
            ("jagriti", "Jagriti Yatra", "Yatri, then ambassador, then selection committee; hosted its founder on a podcast", "2023 to 2026", 4),
            ("", "BIS@80 logo competition", "1st of 3,097 entries, on MyGov", "2026", 6),
            ("iift", "The Policy Gazette, IIFT Delhi", "3rd place", "2026", 4),
        ]),
    ],
)

# kind: single (one item) or group (accordion of items). The chronological journey starts at Icon Creations.
CHAPTERS = [
    dict(id="start", n=0, label="Start", year="Now", board="PLATFORM 0", sub="SRI KRISHNA TAAK", country="IN", mon="charminar", logos=["mu"], biome=0),

    dict(id="icon-creations", n=1, label="Icon Creations", year="2023", board="CAIRO", sub="ICON CREATIONS, 2023", country="EG", mon="pyramids", logos=["icon"], biome=1,
         title="Cairo: where the journey starts", stamp=("IC", "2023"), items=[
             dict(name="Icon Creations", letter=dict(id="icon", btn="See the certificate", title="Icon Creations certificate of paid internship", cap="Confirms the six-week paid placement, 12 June to 26 July 2023, and top-performing intern."), when="Cairo, Jun to Jul 2023", logos=["icon"],
                  r="Recognized as a top-performing intern in a six-week paid placement.",
                  a="Created social content, copy, articles, and research for the agency. Quality-tested a client AI chatbot.",
                  c="My first international operating role, at Icon Creations in Cairo.",
                  src="Source: Icon Creations experience letter and paid-internship certificate (documents held privately)",
                  quote=dict(text="Krishna is a driven, committed, and smart professional with a passion for discovery, and he would be a valuable addition to any team in any industry.",
                             name="Raymond Ayac", role="Marketing Director at Nado\u2019s Jewellery. Managed Sri directly at Icon Creations.", url="https://www.linkedin.com/in/sri-krishna9/details/recommendations/")),
         ]),

    dict(id="campus-government", n=2, label="Government and campus", year="2023 to 2024", board="AHMEDABAD", sub="CAMPUS AND DISTRICT", country="IN", mon="mosque", logos=["telangana", "aiesec", "ted"], biome=4,
         title="Government and campus, 2023 to 2024", stamp=("GC", "2023"), items=[
             dict(name="Collector's Office", letter=dict(id="collector", btn="See the certificate", title="District Collector's internship certificate", cap="Confirms the internship, 18 August to 18 September 2023. Contact details and a family name are covered."), when="Narayanpet, Aug to Sep 2023", logos=["telangana"],
                  r="Worked on the district rollout of Gruha Lakshmi, a ₹12,000-crore scheme covering about 4 million people.",
                  a="Joined 25+ senior government meetings, made 50 field visits and supported 4 grievance sessions with 200+ citizens.",
                  c="The figures are the scheme's size, not a budget I managed.",
                  src="Source: internship certificate from the District Collector (held privately) and résumé"),
             dict(name="AIESEC Ahmedabad", letter=dict(id="aiesec", btn="See the letter", title="AIESEC experience letter", cap="Confirms membership, roles and results, August 2023 to July 2024. Signer's contact details are cropped."), when="Aug 2023 to Jul 2024", logos=["aiesec"],
                  r="Helped secure 10+ exchange approvals and earned Best Team Leader and Best Team recognition.",
                  a="Built international relationships and worked on recruitment and onboarding.",
                  c="A year in a student-run international organization.",
                  src="Source: résumé and AIESEC Ahmedabad experience letter"),
             dict(name="TEDxIIS", when="Dec 2023", logos=["ted"],
                  r="Organiser and licensee of the institute's first TEDx, 250+ attendees.",
                  a="Worked across speakers, sponsorships, and a 30-person organizing team.",
                  c="An event built from the ground up at Gujarat University.",
                  src="Source: résumé; team figures are the team's",
                  thumb=dict(src="assets/work/tedx-team.jpg", alt="The TEDxIIS organizing team standing beside the lit TEDxIIS sign",
                             cap="The TEDxIIS organizing team")),
             dict(name="Kashmir Festival", when="Gandhinagar", logos=["iis"],
                  r="Led 30 students at a festival attended by the Union Home Minister.",
                  a="Ran the student team for the festival.",
                  c="A campus role at the Indian Institute of Sustainability."),
         ]),

    dict(id="field-research", n=3, label="Field and research", year="2024", board="NAGAUR TO DELHI", sub="FIELD, NONPROFIT, POLICY", country="IN", mon="fort", logos=["akshaya", "niti"], biome=6,
         title="Field and research, 2024", stamp=("FR", "2024"), items=[
             dict(name="Shodh Yatra", letter=dict(id="sristi", btn="See the letter", title="SRISTI letter of recommendation, page 1", cap="From Chetan V. Patel, SRISTI. Contact details are cropped."), when="Rajasthan, Jun 2024", logos=[],
                  r="Core organiser of a 140 km Shodh Yatra through 12 villages in Rajasthan.",
                  a="Managed accommodation and the route, supported 20+ meetings, and coordinated with police and district officials.",
                  c="Nearly 90% of post-yatra reports came in. I also joined the Nagaland and Bihar yatras, with SRISTI.",
                  src="Source: SRISTI letter of recommendation, participation certificates and the ICCG 5 photo",
                  thumb=dict(src="assets/work/iccg5-podium.jpg", alt="A speaker at the podium on the stage of the Fifth International Conference on Creativity and Innovation at Grassroots (ICCIG 5) at IIM Ahmedabad, January 2025",
                             cap="Presenting Shodh Yatra learnings at ICCG 5, IIM Ahmedabad, 28 to 30 Jan 2025"),
                  quote=dict(text="He listens carefully, treats everyone with respect, and makes sure no one feels left out.",
                             name="Chetan V. Patel", role="Secretary, SRISTI; National Coordinator, Shodh Yatra. From a letter of recommendation.")),
             dict(name="Akshaya Patra", letter=dict(id="akshaya", btn="See the certificate", title="Akshaya Patra internship certificate", cap="Confirms the internship and asset verification project, 1 to 30 June 2024. Contact details are covered."), when="Ahmedabad, Jun 2024", logos=["akshaya"],
                  r="Verified 700+ assets valued at ₹20+ crore.",
                  a="Reviewed the inventory and developed a QR-based tracking approach.",
                  c="An asset-verification internship in nonprofit operations.",
                  src="Source: résumé (figures); completion certificate, 1 to 30 Jun 2024"),
             dict(name="NITI Aayog", letter=dict(id="niti", btn="See the letter", title="NITI Aayog internship letter", cap="Confirms the internship in the Agriculture vertical, 7 August to 4 October 2024, and a report on the pulses sector. Contact details and reference number are covered."), when="New Delhi, Aug to Oct 2024", logos=["niti"],
                  r="Produced a research recommendation on pulse-market volatility.",
                  a="Analysed production, import, and price data and compared policy choices.",
                  c="A policy research internship focused on agricultural trade.",
                  src="Source: résumé. Research output; adoption is not claimed"),
         ]),

    dict(id="competing", n=4, label="Competing and organising", year="2025 to 2026", board="HARVARD", sub="BOSTON, FEB 2025", country="US", mon="harvard", logos=["harvard", "mu"], biome=9,
         title="Competing and organising, 2025 to 2026", stamp=("CO", "2025"), items=[
             dict(name="HPAIR Impact Challenge", letter=dict(id="hpair", btn="See the acceptance letter", title="HPAIR Harvard Conference 2025 acceptance", cap="Confirms selection for the conference, 7 to 9 February 2025. It does not mention the Impact Challenge."), when="Harvard, Feb 2025", logos=["harvard"],
                  r="Won Round 1 of the HPAIR Impact Challenge on 9 February 2025.",
                  a="Built a finance model for slum schools in Nairobi.",
                  c="A conference competition with participants from 40+ countries. The HPAIR letter confirms the first round only.",
                  src="Source: résumé and HPAIR letter",
                  thumb=dict(src="assets/img/hbs-harvard-business-school.jpg", alt="Sri Krishna standing in front of the Harvard Business School sign",
                             cap="At Harvard Business School during the HPAIR conference")),
             dict(name="Prompt2Profit", when="Three campuses, 2026", logos=["iitgn", "nitw", "svnit"],
                  r="Co-hosted three hackathons at IIT Gandhinagar, NIT Warangal and SVNIT Surat.",
                  a="Hosted them representing Masters' Union.",
                  c="Event totals from my résumé: 412 registrants, 236 teams and 86 organisations. Not a personal result.",
                  src="Source: résumé and my LinkedIn posts"),
             dict(name="Soft Launch", when="Venture", logos=[],
                  r="Generated ₹1 lakh+ in team revenue.",
                  a="Co-built a six-person commerce operation using Shopify, Razorpay, and Shiprocket.",
                  c="A hands-on entrepreneurial experiment. The revenue is the team's, not mine.",
                  src="Source: résumé"),
             dict(name="Bharat Builders Prize", when="Growth team", logos=["mu"],
                  r="Served on the growth team for a national AI competition.",
                  a="Designed hackathon strategy, and brought internships and live industry projects to campus with companies including Modi Industries and Fetch.ai.",
                  c="A role in the Masters' Union Director's Office. The ₹10 lakh was the winner's prize, not mine.",
                  src="Source: résumé"),
             dict(name="Jagriti Yatra", when="2023 to 2026", logos=["jagriti"], thumb=dict(src="assets/work/jagriti-train.jpg", alt="Sri Krishna Taak holding the Indian flag beside the Jagriti Yatra train", cap="Beside the Jagriti Yatra train"),
                  r="Yatri in 2023, ambassador in 2024 and 2025, selection committee in 2026.",
                  a="In 2026, hosted a podcast and moderated a fireside chat with Shashank Mani, MP and founder of Jagriti Yatra.",
                  c="Four years with the same entrepreneurship journey, from participant to helping select.",
                  src="Source: my own account and r\u00e9sum\u00e9"),
             dict(name="Awards and reach", letter=dict(id="iift", btn="See the result", title="Policy Gazette 2026 result message", cap="Message from Team Praxis, IIFT Delhi, announcing third position. From my LinkedIn post."), when="2026", logos=["iift"],
                  r="3rd place, The Policy Gazette 2026, IIFT Delhi.",
                  a="2nd runner-up of 90 teams, goSTOPS One Day Challenge.",
                  c="11,058 LinkedIn followers on 25 November 2026.",
                  src="Source: résumé and my LinkedIn profile"),
         ]),

    dict(id="resumefit", n=5, label="ResumeFit", year="2026", board="RESUMEFIT", sub="BUILT AND LAUNCHED", country="IN", mon="skyline", logos=[], biome=10,
         title="ResumeFit: a résumé tool that cannot invent", stamp=("RF", "NOV 26"), items=[
             dict(name="ResumeFit", when="Built and launched, Nov 2026", logos=[], more="resumefit",
                  r="Built and launched an AI-assisted résumé-tailoring web app.",
                  a="Developed document parsing, job matching, five templates, an application tracker, and a guardrail against invented experience.",
                  c="A personal product build to make role-specific applications easier. I have since left the project.",
                  proof=[("Live product (first load may take up to a minute)", "https://resumefit-xrme.onrender.com/"), ("Product Hunt listing", "https://www.producthunt.com/products/resumefit-3")],
                  thumb=dict(src="assets/work/rf-live-landing.jpg", alt="The ResumeFit home page with the headline 'A tailored resume for every job. Every line true.'",
                             cap="ResumeFit home page, captured 24 Nov 2026")),
         ]),

    dict(id="saathi", n=6, label="First prizes", year="2026", board="1ST PRIZE", sub="BIS AND SAATHI", country="IN", mon="temple", logos=[], biome=2,
         title="Saathi: First Prize at Tetr LaunchLab", stamp=("SA", "2026"), items=[
             dict(name="BIS@80 logo competition", when="MyGov, Nov 2026", logos=[],
                  r="1st of 3,097 entries in the BIS@80 Commemorative Logo Design Competition.", a="", c="",
                  proof=[("See the MyGov announcement", "https://blog.mygov.in/winner-announcement-for-bis-80-commemorative-logo-design-competition-2026/")]),
             dict(name="Saathi", when="Prototype, 2026", logos=[],
                  r="Won First Prize at Tetr LaunchLab, a 3-day startup sprint, with a working Saathi prototype and a US$300 cash prize.",
                  a="Prototyped a way for families to organize healthcare documents and care information.",
                  c="A personal healthcare coordination experiment, judged on distribution, marketing strategy and execution. I have since left the project.",
                  src="Source: Tetr LaunchLab certificate, issued 8 May 2026",
                  thumb=dict(src="assets/work/tetr-certificate.jpg", alt="Tetr LaunchLab Certificate of Achievement awarding Sri Krishna First Prize in a 3-day startup sprint, with a 300 US dollar cash prize, issued 8 May 2026",
                             cap="Tetr LaunchLab certificate, 8 May 2026")),
         ]),

    dict(id="caseunion", n=7, label="CaseUnion and Careers Club", year="2026", board="CASEUNION 4.0", sub="MASTERS' UNION", country="IN", mon="indiagate", logos=["mu"], biome=7,
         title="CaseUnion and the career clubs", stamp=("CU", "NOV 26"), items=[
             dict(name="CaseUnion 4.0", when="CaseUnion Head, Nov to Dec 2026", logos=["mu"], more="caseunion",
                  r="4,800+ registrations from 659 colleges, including 19 IIMs and 8 IITs.",
                  a="Led 7 competitions, built AI outreach agents, and secured ₹5,47,800 in sponsorship and partner value.",
                  c="86 finalist teams, with judges from Bain, Cvent, Ditto by Finshots and Thinking Spree. Masters' Union's first Harvard collaboration, with Harvard Business Impact.",
                  proof=[("Event page on Unstop", "https://unstop.com/college-fests/caseunion-40-masters-union-school-of-business-519098")],
                  thumb=dict(src="assets/work/cu-thumb.jpg", alt="CaseUnion 4.0 logo and puzzle artwork",
                             cap="CaseUnion 4.0, Masters' Union")),
             dict(name="Careers Club", when="Elected VP, 2026", logos=["mu"],
                  r="35+ events in 5 months, with 4,000+ participants.",
                  a="Lead 13 career clubs as elected VP, including Consulting, Marketing, Product Management, AI and FinTech.",
                  c="₹25 lakh budget, 3 full-day hackathons, a podcast and 400,000+ impressions.",
                  src="Source: résumé"),
             dict(name="8X hackathon", when="30 Aug 2026", logos=["mu"],
                  r="Organised a one-day mobile app hackathon with 8X, a London-based company.",
                  a="Coordinated 8X, Student Affairs, students, volunteers, mentors and judges as the point of contact.",
                  c="At Masters' Union. Students went from idea to prototype and pitch in a day.",
                  src="Source: my own account"),
         ]),

    dict(id="contact", n=8, label="Next stop", year="Available now", board="NEXT STOP", sub="A PROBLEM TO MOVE", country="IN", mon="sunrise", logos=[], biome=8,
         title="Bring me an unclear problem", stamp=("GO", "NOW"), contact=True, items=[
             dict(name="Internship or full-time role", when="Available immediately", logos=[],
                  r="I am looking for an internship or full-time role in a founder's office, consulting or strategy team, and can start immediately.",
                  a="I would like to own one unclear problem and move it forward with your team.",
                  c="If you are hiring, or have a problem like that, send me the problem and a time that suits you."),
         ]),
]

# Letter images in assets/proof are redacted copies; never add an unredacted scan.
# Longer write-ups for the two featured stories. Blocks: h, p, ul, fig, timeline, nums.
CASES = {
    "caseunion": dict(
        title="CaseUnion 4.0: a national case competition",
        meta=[("Role", "CaseUnion Head and VP Careers"), ("Where", "Masters' Union, Gurugram"), ("When", "2026; finale 12 Dec")],
        lead="I led Masters' Union's national case competition from first outreach to finale.",
        blocks=[
            dict(fig=dict(src="assets/work/cu-event-cover.jpg", alt="CaseUnion 4.0 banner: National Business Case Competition, finale 12 December 2026, prize pool 5 lakh rupees, co-powered by Aerostar Helmets, Harvard Business Impact as content provider, case partners Thinking Spree, Jagriti Yatra and Ditto by Finshots",
                          cap="The event banner, with partners and their roles")),
            dict(h="Results", ul=[
                "4,800+ registrations from 659 colleges, including 19 IIMs and 8 IITs.",
                "7 competitions and 671,718 impressions.",
                "₹5,47,800 in sponsorship and partner value from 6 partners.",
                "86 teams in a ₹5 lakh finale, with judges from Bain & Company, Cvent, Ditto by Finshots and Thinking Spree.",
                "Masters' Union's first collaboration with Harvard, with Harvard Business Impact as content partner."]),
            dict(h="How I did it", ul=[
                "The problem: we needed sponsors and entries from across India, and writing to each person by hand was too slow.",
                "The fix: I built AI agents on Muse that helped us send each person a custom message.",
                "The team: I coordinated student clubs and campus teams to drive registrations."]),
            dict(h="Speaking", p=[
                "I was invited to speak about case competitions and careers at Ramaiah University's Arthabodha Economics Club (online, 30 Sep 2026) and at Fetch-a-thon 3.0 at Masters' Union (11 Oct 2026, as VP Careers)."],),
            dict(fig=dict(src="assets/work/fetchathon-speaker.jpg", alt="Fetch-a-thon 3.0 speaker poster: Sri Krishna, VP Careers, Masters' Union, 11 October 2026, 10 AM to 2 PM, Masters' Union Gurugram",
                          cap="Fetch-a-thon 3.0 speaker poster, 11 Oct 2026")),
            dict(h="Careers Club", p=[
                "As elected VP, I organised 35+ events in 5 months across 13 clubs on a ₹25 lakh budget. They drew 4,000+ participants and 400,000+ impressions."]),
        ],
        proof=[("Event page on Unstop", "https://unstop.com/college-fests/caseunion-40-masters-union-school-of-business-519098")],
    ),
    "resumefit": dict(
        title="ResumeFit: a résumé tool that cannot invent",
        meta=[("Role", "Builder"), ("Built with", "Claude (AI-assisted development)"), ("Status", "I have since left the project. The site is still online.")],
        lead="ResumeFit rebuilds a résumé around one job posting using only what the user has done, and reports the requirements they cannot honestly claim. I built it with Claude and launched it in November 2026. I have since left the project.",
        blocks=[
            dict(h="What I built", p=[
                "Sign-up with email confirmation, PDF and Word résumé import into a structured profile, a tailoring pipeline, a match report, five résumé templates, chat refinement, an application tracker, and a free keyword checker that needs no account."]),
            dict(h="The guardrail, enforced three times", ul=[
                "The prompt lets the model cite only fact ids it was given, and every number must appear in a cited fact.",
                "A validator drops bullets without valid citations, restores your own wording when a number was invented, removes skills that are not in your profile, and turns unsupported matches into gaps.",
                "The database re-checks every citation before a version is saved."],
                note="From the project README. The repository is private, so this is documented, not publicly inspectable."),
            dict(fig=dict(src="assets/work/rf-rejected-claim.jpg", alt="Two cards: 'What you wrote: Managed a budget of $4.5K' and an AI rewrite with $4.5M struck out and stamped Rejected, number changed",
                          cap="Product Hunt launch graphic with sample text. It illustrates the rule; it is not a real user's résumé.")),
            dict(fig=dict(src="assets/work/rf-app-doc.jpg", alt="The ResumeFit app showing a tailored one-page résumé for a fictional finance analyst",
                          cap="The app's résumé view with a fictional profile and test data.")),
            dict(h="A product decision", timeline=[
                ("7 Nov 2026", "First commit. A $4, 30-day pass was part of the design."),
                ("About 12 Nov", "Product Hunt launch with one free preview, then $4 for 30 days."),
                ("14 Nov", "I paused payments and made the product free during the beta."),
            ], p=["I made it free because the paid pass was not converting. The dates come from the commit history. The Product Hunt listing shows that it shipped; I have no paying users or traction numbers to report."]),
        ],
        proof=[("Open ResumeFit (first load may take up to a minute)", "https://resumefit-xrme.onrender.com/"), ("Product Hunt listing", "https://www.producthunt.com/products/resumefit-3")],
    ),
}


# What a visitor reads at each stop: one big line and one short sentence (25 words at most). Everything else sits behind a button.
# At most three experiences per stop. The rest are on the board at the last stop.
TITLES = {"icon-creations": "Cairo", "campus-government": "Government and campus", "field-research": "In the field", "competing": "Harvard and after",
          "resumefit": "ResumeFit", "saathi": "Two first prizes", "caseunion": "CaseUnion and Careers Club", "contact": "Let's talk"}
SHORT = {
    "Icon Creations": ("Top-performing intern", "Six paid weeks writing content for BMW and KIA. It was my first job abroad."),
    "Collector's Office": ("A \u20b912,000 crore scheme, one district", "I helped with the rollout: 50 field visits and 4 public grievance sessions."),
    "TEDxIIS": ("My college's first TEDx", "I got the licence and led a team of 30. More than 250 people came."),
    "AIESEC Ahmedabad": ("Best Team Leader", "I recruited and trained members, and helped get 10+ exchanges approved."),
    "Shodh Yatra": ("140 km, 12 villages", "I planned the route and stays, and worked with police and district officials."),
    "Akshaya Patra": ("\u20b920+ crore of assets checked", "I verified 700+ assets in a month and proposed a QR system to track them."),
    "NITI Aayog": ("Why do pulse prices swing?", "I studied 15 years of data and recommended a steadier trade policy."),
    "HPAIR Impact Challenge": ("Won Round 1 at Harvard", "My finance model was for slum schools in Nairobi. Participants came from 40+ countries."),
    "Jagriti Yatra": ("From passenger to selection committee", "Four years with the same train journey. This year I hosted its founder on a podcast."),
    "Soft Launch": ("\u20b91 lakh+ in team sales", "Six of us sold wall art, perfume and drones online."),
    "ResumeFit": ("A r\u00e9sum\u00e9 tool that can't make things up", "It rejects any claim it can't trace back to you. I built it with Claude and have since left the project."),
    "BIS@80 logo competition": ("1st of 3,097 entries", "I won the Government of India's logo contest for 80 years of the Bureau of Indian Standards, and its \u20b91 lakh prize."),
    "Saathi": ("1st Prize in a 3-day sprint", "A prototype that helps families organise healthcare documents. I have since left the project."),
    "CaseUnion 4.0": ("659 colleges signed up", "I led the team behind 4,800+ registrations, 86 finalist teams and 6 partners."),
    "Careers Club": ("35+ events in 5 months", "More than 4,000 people took part. I lead the 13 clubs as elected VP."),
    "Internship or full-time role": ("", "I'm looking for an internship or full-time role in a founder's office, consulting or strategy team. I can start now."),
}
for _c in CHAPTERS:
    if _c["id"] in TITLES:
        _c["title"] = TITLES[_c["id"]]
        _c["label"] = TITLES[_c["id"]]
    if _c.get("items"):
        _c["items"] = [dict(i, big=SHORT[i["name"]][0], one=SHORT[i["name"]][1]) for i in _c["items"] if i["name"] in SHORT]
        _c["items"].sort(key=lambda i: list(SHORT).index(i["name"]))
        for i in _c["items"]:
            assert len(i["one"].split()) <= 25, i["name"]
