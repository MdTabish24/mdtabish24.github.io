"""Writes the text pages (about, offline AI, projects), sitemap.xml and robots.txt. Run after editing the content below."""
import json, subprocess
from datetime import date
from html import escape
from pathlib import Path

R = Path(__file__).resolve().parent.parent
S = "https://mdtabish24.github.io/"
G = "https://github.com/MdTabish24/"
PERSON = {"@type": "Person", "@id": S + "#tabish", "name": "Tabish Ansari", "alternateName": ["Mohammad Tabish Ansari", "Tabish", "MdTabish24"], "url": S, "image": S + "assets/tabish-ansari.jpg",
          "jobTitle": "Full-Stack Developer and AI Builder", "sameAs": ["https://github.com/MdTabish24", "https://www.linkedin.com/in/tabish-ansari-81430b375", "https://x.com/Ansari_MdTabish", "https://www.instagram.com/md.tabish_ansari"]}
a = lambda h, t: f'<a href="{h}">{t}</a>'
ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
BY = 'Built by ' + a("/about/", "Tabish Ansari") + ' (' + a("https://github.com/MdTabish24", "@MdTabish24 on GitHub") + ').'

PAGES = {}


def page(path, title, desc, body, ld=None, img=None):
    PAGES[path] = (title, desc, body, ld or {}, img)


def software(name, desc, os_, cat, repo, dl=None):
    d = {"@type": "SoftwareApplication" if dl else "SoftwareSourceCode", "name": name, "description": desc, "author": {"@id": S + "#tabish"}}
    d.update({"operatingSystem": os_, "applicationCategory": cat, "downloadUrl": dl, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}} if dl else {"codeRepository": repo})
    return d


page("about/", "Tabish Ansari on GitHub (MdTabish24): developer, offline AI and full stack",
     "Tabish Ansari is a developer from Bhiwandi, Maharashtra. GitHub username MdTabish24. Builds offline AI Android apps with on-device LLMs, Java Spring Boot services and React, Node and PostgreSQL products.",
     f"""<h1>Tabish Ansari, MdTabish24 on GitHub</h1>
<p>I am Mohammad Tabish Ansari, a developer from Bhiwandi, Maharashtra, India. My GitHub username is {a("https://github.com/MdTabish24", "MdTabish24")}. I build offline AI apps that run language models on the phone, backend services in Java and Python, and full-stack web products.</p>
<img class="shot" style="width:min(100%,300px)" src="/assets/tabish-ansari.jpg" alt="Tabish Ansari, developer, MdTabish24 on GitHub" width="900" height="1084">
<h2>What I work on</h2>
{ul(["<b>Offline AI and on-device LLMs:</b> " + a("/projects/youlearn/", "YouLearn") + ", an Android study app that works with no internet, and " + a("/projects/nova/", "Nova") + ", an offline assistant.", "<b>Java and Spring Boot:</b> a " + a("/projects/course-checkout/", "checkout service") + " with PostgreSQL, Excel export, UPI QR and PDF receipts.", "<b>React, Node, TypeScript, PostgreSQL:</b> " + a("/projects/chat-orbitor/", "Chat Orbitor") + ", one inbox for seven messaging platforms.", "<b>Python automation:</b> an " + a("/projects/ai-whatsapp-automation/", "AI WhatsApp lead assistant") + ".", "<b>AI security:</b> " + a("/projects/hide-normalize-prove/", "Hide, Normalize, Prove") + ", side-channel defences for adversarial AI testing."])}
<h2>Experience and education</h2>
{ul(["Full Stack Developer and Automation Engineer, Manav Seva Sanstha, August 2024 to June 2026", "Web Development Intern, CODTECH IT Solutions, July to August 2024", "B.Sc. Information Technology, B.K. Birla College, Kalyan, 2023 to 2026, GPA 9.70"])}
<h2>Questions</h2><h3>Who is Tabish Ansari?</h3><p>A full-stack and Android developer from Bhiwandi, India, who works on offline AI and on-device LLMs.</p><h3>What is the GitHub username of Tabish Ansari?</h3><p>MdTabish24. The profile is at https://github.com/MdTabish24.</p>
<h2>Find me</h2>
<p>{a("https://github.com/MdTabish24", "GitHub: MdTabish24")} · {a("https://www.linkedin.com/in/tabish-ansari-81430b375", "LinkedIn")} · {a("https://x.com/Ansari_MdTabish", "X")} · {a("https://www.instagram.com/md.tabish_ansari", "Instagram")}</p>""",
     {"@type": "ProfilePage", "mainEntity": {"@id": S + "#tabish"}})

FAQ = [("What is an on-device LLM?", "A language model whose weights are stored on the phone and whose computation happens on the phone's own processor. Prompts and answers do not travel to a server."),
       ("Does offline AI work with no internet at all?", "Yes, once the model file has been downloaded. After that the app can work in airplane mode."),
       ("How much RAM does an offline LLM need on Android?", "As a rule of thumb, a 4-bit model needs about as much free memory as its file size plus a few hundred megabytes for the context. Models of 1B to 1.5B suit phones with 4 to 6 GB of RAM, and 3B to 4B models want 8 GB."),
       ("Is an offline LLM as good as ChatGPT?", "No. A small local model knows less and reasons less well. It wins on privacy, cost and working without a network, and it does well when the answer is in text you give it.")]
page("offline-ai/", "Offline AI on Android: a practical guide to on-device LLMs",
     "A practical guide to offline AI on Android: which on-device LLMs fit a phone, how much RAM they need, and how to answer from documents without a server. By Tabish Ansari.",
     f"""<h1>Offline AI on Android: a practical guide to on-device LLMs</h1>
<p>I built {a("/projects/youlearn/", "YouLearn")}, a study app whose AI runs on the phone, and contributed to {a("/projects/nova/", "Nova")}. This is the advice I would give someone starting out. {a("/about/", "Tabish Ansari")}, {a("https://github.com/MdTabish24", "MdTabish24 on GitHub")}.</p>
<h2>Why run an LLM on the phone</h2>
{ul(["<b>Privacy:</b> the question never leaves the device.", "<b>Cost:</b> no API bill for each message.", "<b>Reach:</b> it works on a train, in a village, or in airplane mode."])}
<h2>Which model fits which phone</h2>
<div class="scroll"><table><tr><th>Model</th><th>4-bit size, roughly</th><th>Phone</th></tr><tr><td>SmolLM2 360M</td><td>400 MB</td><td>2 to 3 GB RAM</td></tr><tr><td>Llama 3.2 1B</td><td>750 MB</td><td>4 GB RAM</td></tr><tr><td>Gemma 3 1B</td><td>770 MB</td><td>4 GB RAM, multilingual</td></tr><tr><td>Qwen 2.5 1.5B</td><td>1.0 GB</td><td>4 to 6 GB RAM</td></tr><tr><td>Qwen 2.5 3B</td><td>2.0 GB</td><td>6 to 8 GB RAM</td></tr><tr><td>Phi-4 Mini 3.8B</td><td>2.4 GB</td><td>8 GB RAM</td></tr><tr><td>Gemma 3 4B</td><td>2.4 GB</td><td>8 GB RAM</td></tr></table></div>
<h2>What runs the model</h2>
<p>llama.cpp is the usual choice for GGUF models on Android and is called from Kotlin through JNI. sherpa-onnx covers offline speech recognition and text-to-speech. Google's ML Kit covers OCR.</p>
<h2>What goes wrong first</h2>
{ul(["<b>Memory:</b> Android kills an app that takes too much. Keep the context small and unload the model when it is not needed.", "<b>Heat:</b> long answers slow the phone down. Stream tokens and let the user stop.", "<b>Long documents:</b> a small model cannot read a whole PDF. Search the text first and pass on only the best passages.", "<b>Confident mistakes:</b> show where an answer came from, so the reader can check it."])}
<h2>Questions people ask about offline LLMs</h2>
{"".join(f"<h3>{q}</h3><p>{t}</p>" for q, t in FAQ)}
<p>Hinglish mein padho: {a("/offline-ai-kya-hai/", "Offline AI kya hai")}</p>""",
     {"@type": "TechArticle", "headline": "Offline AI on Android: a practical guide to on-device LLMs", "author": {"@id": S + "#tabish"}, "datePublished": "2026-11-30", "image": S + "assets/proj/youlearn.webp"}, "youlearn")
page("offline-ai-kya-hai/", "Offline AI kya hai? Bina internet phone par AI kaise chalta hai",
     "Offline AI aur on-device LLM kya hota hai, kaunsa model kis phone par chalega, kitni RAM chahiye aur kya kami hai. Tabish Ansari ki Hinglish guide.",
     f"""<h1>Offline AI kya hai? Bina internet phone par AI kaise chalta hai</h1>
<p>Offline AI ka matlab hai ki AI model tumhare phone ke andar hi chalta hai. Sawaal kisi server par nahi jaata, isliye internet ki zaroorat nahi padti. Main {a("/about/", "Tabish Ansari")} hoon, maine {a("/projects/youlearn/", "YouLearn")} naam ka offline AI study app banaya hai.</p>
<h2>On-device LLM kya hota hai</h2><p>LLM yaani language model, jo text samajhta aur likhta hai. Jab uski file phone mein save ho aur hisaab phone ka processor kare, to use on-device LLM kehte hain.</p>
<h2>Kitni RAM chahiye</h2>{ul(["2 se 3 GB RAM: bahut chhote model, jaise SmolLM2 360M", "4 se 6 GB RAM: 1B se 1.5B wale model, jaise Llama 3.2 1B, Gemma 3 1B, Qwen 2.5 1.5B", "8 GB RAM: 3B se 4B wale model, jaise Phi-4 Mini aur Gemma 3 4B"])}
<h2>Fayde</h2>{ul(["Privacy: tumhari baat phone se bahar nahi jaati", "Har message ka koi kharcha nahi", "Airplane mode mein bhi chalta hai"])}
<h2>Kami</h2>{ul(["ChatGPT jaise bade model se kam jaanta hai", "Pehli baar model download karna padta hai, 400 MB se 2.4 GB tak", "Lambe jawab mein phone garam ho sakta hai"])}
<p>English guide: {a("/offline-ai/", "Offline AI on Android")}</p>""",
     {"@type": "Article", "headline": "Offline AI kya hai? Bina internet phone par AI kaise chalta hai", "author": {"@id": S + "#tabish"}, "datePublished": "2026-11-30", "inLanguage": "hi-Latn"})

page("projects/youlearn/", "YouLearn: offline AI study app for Android with on-device LLMs",
     "YouLearn is an offline AI study app for Android. On-device LLMs, document Q&A, OCR, transcription and voice with no internet. By Tabish Ansari, with Sumit Dubey.",
     f"""<h1>YouLearn: an offline AI study app for Android</h1><p>YouLearn is a study companion that runs on-device LLMs, so notes, questions and recordings stay on the phone. Led by {a("/about/", "Tabish Ansari")} ({a("https://github.com/MdTabish24", "@MdTabish24 on GitHub")}), developed with {a("https://github.com/Sumit0ubey", "Sumit Dubey")}.</p>
{ul(["Chat with local models, with no internet after the first download", "Questions about PDF, DOCX, PPTX, TXT and images, with OCR", "Offline transcription of audio notes, with summaries and key points", "Voice input and text-to-speech with several accents", "Exam Predictor: counts which topics come up most in past papers", "Key points, diagrams and PDF export"])}
<h2>Release</h2><p>YouLearn is being prepared for Google Play. The source code is private.</p>
<p>{a("https://youtu.be/ba7FUcpySbg", "Watch the video")} · {a("/offline-ai/", "Guide to offline AI on Android")}</p>""",
     {"@type": "SoftwareApplication", "name": "YouLearn", "description": "Offline AI study app with on-device LLMs", "operatingSystem": "Android 8.0+", "applicationCategory": "EducationalApplication", "author": [{"@id": S + "#tabish"}, {"@type": "Person", "name": "Sumit Dubey"}]}, "youlearn")
page("projects/nova/", "Nova: offline AI assistant for Android, 9+ local models",
     "Nova is an offline AI assistant for Android with 9+ on-device models, voice, OCR and transcription. Tabish Ansari is a contributor.",
     f"""<h1>Nova: an offline AI assistant for Android</h1><p>Nova runs chat and voice entirely on the phone. I am a contributor; the repository belongs to {a("https://github.com/Sumit0ubey/Nova", "Sumit0ubey")}. {a("/about/", "About Tabish Ansari")}.</p>
{ul(["9+ on-device models, including SmolLM, Qwen, Llama, Phi and Mistral", "Offline speech recognition with Vosk, and text-to-speech with 10+ accents", "Picture-in-picture voice mode that floats over other apps", "Image and document analysis with OCR and object detection", "Saved conversations, custom instructions and voice controls"])}
<p>{a("https://github.com/Sumit0ubey/Nova", "Source code")} · {a("/offline-ai/", "Offline AI on Android")}</p>""",
     software("Nova", "Offline AI assistant for Android", "Android 8.0+", "UtilitiesApplication", "https://github.com/Sumit0ubey/Nova", "https://github.com/Sumit0ubey/Nova/releases/download/v1.0.0/Nova.apk"), "nova")
page("projects/chat-orbitor/", "Chat Orbitor: unified inbox for seven messaging platforms (React, Node, PostgreSQL)",
     "Chat Orbitor puts Telegram, X, LinkedIn, Instagram, WhatsApp Business, Facebook Pages and Teams in one real-time inbox. React, Node, TypeScript, PostgreSQL, Redis. By Tabish Ansari.",
     f"""<h1>Chat Orbitor: one inbox for seven platforms</h1><p>Telegram, X, LinkedIn, Instagram Business, WhatsApp Business, Facebook Pages and Microsoft Teams, read and answered from one place. {BY}</p>
{ul(["Real-time sync over WebSockets (Socket.IO)", "Messages and platform tokens encrypted at rest", "Job queue and cache on Redis", "JWT authentication, Docker Compose for the whole stack"])}
<p>Stack: React, TypeScript, Tailwind CSS, Node.js, Express, PostgreSQL, Redis.</p><p>{a(G + "Chat-Integrator", "Source code")} · {a("https://chatorbitor.onrender.com/", "Live")}</p>""",
     software("Chat Orbitor", "Unified inbox for seven messaging platforms", "", "", G + "Chat-Integrator"), "chatorbit")
page("projects/ai-whatsapp-automation/", "AI WhatsApp automation in Python: Hinglish lead replies on the Cloud API",
     "Python and Flask service that answers WhatsApp leads in Hinglish with the Meta Cloud API and OpenAI, and syncs them to Google Sheets. By Tabish Ansari.",
     f"""<h1>AI WhatsApp automation for leads</h1><p>A Flask backend that receives WhatsApp leads through Meta's Cloud API, replies in Hinglish with context, and keeps a lead sheet up to date. {BY}</p>
{ul(["Webhook verification, filtering and message status tracking", "Short-term memory for each phone number", "Google Sheets sync in real time", "Protected dashboard for single and bulk messages", "CSRF protection and request limits per number"])}
<p>{a("https://drive.google.com/file/d/1ZQ-Iy7yekYV09rWCxYheWMAuwQzAuspA/view?usp=sharing", "Video")}</p>""", None, "whatsapp")
page("projects/course-checkout/", "Spring Boot course checkout with UPI QR, PDF receipts and Excel export",
     "Java 17 and Spring Boot 3.2 checkout service with PostgreSQL, Apache POI Excel export, ZXing UPI QR and iText PDF receipts. By Tabish Ansari.",
     f"""<h1>Course checkout in Java and Spring Boot</h1><p>A single-page checkout for a training institute, built to be simple to run. {BY}</p>
{ul(["Registrations and payments stored in PostgreSQL", "Every submission mirrored to Excel with Apache POI", "UPI QR generated with ZXing, PDF receipt with iText", "Receipt emailed through JavaMail", "Docker image for deployment"])}
<p>{a(G + "COURSE-WEBSITE-WITH-AUTOPAY-SYSTEM", "Source code")}</p>""", software("Course Checkout", "Spring Boot checkout with UPI QR and PDF receipts", "", "", G + "COURSE-WEBSITE-WITH-AUTOPAY-SYSTEM"))
page("projects/hide-normalize-prove/", "Hide, Normalize, Prove: side-channel defences for adversarial AI testing",
     "Hackathon proof of concept for securing adversarial AI safety testing: timing normalization, restricted feedback and a signed audit trail, measured against 11 attacks.",
     f"""<h1>Hide, Normalize, Prove</h1><p>Team Ctrl Alt Elite's entry for the Bayora challenge on securing adversarial AI safety testing. If a red team can learn a secret filter rule from timing, errors or logs, the test is worthless. {BY}</p>
{ul(["Hide: the red team is locked in its own network and reaches one gateway", "Normalize: every reply has the same shape and arrives at the same moment", "Prove: each event goes into a signed hash-chain audit"])}
<p>We built 11 attacks and measured each one: 7 stopped, 4 reduced but not closed, 1 more group out of scope. The project does not claim zero leakage.</p><p>{a(G + "hide-normalize-prove", "Source code and measurements")}</p>""", software("Hide, Normalize, Prove", "Side-channel defences for adversarial AI testing", "", "", G + "hide-normalize-prove"))
page("projects/interviewflow/", "InterviewFlow AI: mock interviews with voice, feedback and replay (Next.js)",
     "InterviewFlow AI is a Next.js and TypeScript mock interview app with resume-based questions, voice answers, feedback and replay. By Tabish Ansari.",
     f"""<h1>InterviewFlow AI</h1><p>A mock interviewer that reads a resume, asks questions for the role and adapts to the answers. {BY}</p>
{ul(["Voice and text answers with the Web Speech API", "Confidence, emotion and topic-level feedback", "Recording and replay with a synced transcript", "Data kept in the browser, no backend"])}
<p>{a(G + "Eduquest", "Source code")} · {a("https://youtu.be/CILUwN-Xw7I", "Video")}</p>""", software("InterviewFlow AI", "AI mock interviews in Next.js", "", "", G + "Eduquest"), "interviewer")

js = "const s=require('fs').readFileSync(process.argv[1],'utf8');const G='https://github.com/MdTabish24/',D=i=>`https://drive.google.com/file/d/${i}/view?usp=sharing`;console.log(JSON.stringify(eval(s.match(/const ALL=(\\[[\\s\\S]*?\\]);\\r?\\n/)[1])))"
ALL = json.loads(subprocess.run(["node", "-e", js, str(R / "app.js")], capture_output=True, text=True, encoding="utf-8", check=True).stdout)
own = {"youlearn": "youlearn", "nova": "nova", "chatorbit": "chat-orbitor", "whatsapp": "ai-whatsapp-automation", "interviewer": "interviewflow"}
items = ""
for f, n, t, v, r, l in [(x + [None] * 6)[:6] for x in ALL]:
    ln = " · ".join(a(u, k) for u, k in ((v, "video"), (r, "code"), (l, "APK" if l and l.endswith(".apk") else "live")) if u)
    items += f'<article><img src="/assets/proj/{f}.webp" alt="{escape(n)}, {escape(t)}" width="520" height="289" loading="lazy"><h2>{a("/projects/" + own[f] + "/", n) if f in own else n}</h2><p>{escape(t)}</p><p>{ln}</p></article>'
items += f'<article><h2>{a("/projects/course-checkout/", "Course Checkout")}</h2><p>Java and Spring Boot checkout with UPI QR and PDF receipts</p></article><article><h2>{a("/projects/hide-normalize-prove/", "Hide, Normalize, Prove")}</h2><p>Side-channel defences for adversarial AI testing</p></article>'
page("projects/", "Projects by Tabish Ansari (MdTabish24): offline AI, Android, Java, Python, React",
     "All projects by Tabish Ansari with source code, videos and live links: on-device LLM Android apps, Spring Boot, Flask, React and Node products.",
     f'<h1>Projects by Tabish Ansari</h1><p>Everything below was built by Tabish Ansari, {a("https://github.com/MdTabish24", "MdTabish24 on GitHub")}, or with a team where the page says so.</p><div class="grid">{items}</div>', {"@type": "CollectionPage", "name": "Projects by Tabish Ansari"})

CSS = "<style>main{padding:34px clamp(18px,5vw,64px) 48px;max-width:980px}main h1{font-weight:600;font-size:clamp(30px,4.4vw,46px);line-height:1.15;letter-spacing:-.02em;margin-bottom:16px}main h2{margin:30px 0 8px}main h3{margin:20px 0 4px;font-size:18px;font-weight:600}main p,main li,main td,main th{color:var(--ink2);font-size:17px;line-height:1.6;max-width:68ch}main li{margin:5px 0}main b{color:var(--ink)}main a{color:var(--ink);text-decoration:underline;text-underline-offset:3px;text-decoration-color:#68727c}main code{font:15px var(--mono);color:var(--ink)}.scroll{overflow-x:auto}table{border-collapse:collapse}td,th{border:1px solid var(--line);padding:7px 16px;text-align:left}.shot{width:min(100%,520px);height:auto;border:1px solid var(--line2);border-radius:14px;margin:18px 0;filter:grayscale(1) brightness(.85)}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px;margin-top:24px}.grid article{border:1px solid var(--line);border-radius:14px;padding:14px}.grid img{width:100%;height:auto;border-radius:9px;filter:grayscale(1) brightness(.75)}.grid h2{font-size:18px;margin:10px 0 2px}.grid p{font-size:15px}nav.top{display:flex;gap:20px;flex-wrap:wrap}</style>"
for path, (title, desc, body, ld, img) in PAGES.items():
    crumbs = [("Home", S)] + ([("Projects", S + "projects/")] if path.startswith("projects/") and path != "projects/" else []) + [(title.split(":")[0], S + path)]
    graph = {"@context": "https://schema.org", "@graph": [PERSON, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]}
    if ld:
        graph["@graph"].append({**ld, "url": S + path})
    if path == "offline-ai/":
        graph["@graph"].append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in FAQ]})
    if img:
        body = body.replace("</p>", f'</p><img class="shot" src="/assets/proj/{img}.webp" alt="{escape(title)}" width="520" height="289">', 1)
    f = R / path / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{S}{path}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{S}{path}"><meta property="og:image" content="{S}assets/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#05070a">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">{CSS}
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script></head>
<body><div class="bg" aria-hidden="true"></div><div class="frame"><header class="bar"><a class="handle" href="/">Tabish Ansari</a><nav class="top"><a href="/about/">About</a><a href="/projects/">Projects</a><a href="/offline-ai/">Offline AI</a><a href="https://github.com/MdTabish24">GitHub</a></nav></header>
<main>{body}</main><footer><span>&gt; “Code · Automate · Secure · Build”</span><a href="/">mdtabish24.github.io</a></footer></div></body></html>
""".encode())
today = date.today().isoformat()
(R / "sitemap.xml").write_bytes(('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{S}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in ["", *PAGES]) + "</urlset>\n").encode())
(R / "robots.txt").write_bytes(f"User-agent: *\nAllow: /\n\nSitemap: {S}sitemap.xml\n".encode())
print(len(PAGES), "pages")
