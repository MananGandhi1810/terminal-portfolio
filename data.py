# Portfolio content from MananGandhi1810/portfolio-v2 at 536b6f5.
bio = "I'm a 20-year-old computer engineering student at NMIMS MPSTME. I like to code and build projects. I'm experienced in App Development, Backend Development, Cybersecurity, and AI/ML. I am currently working as a Mid Frequency Trading Intern at IkiQuant Technologies. I love participating in hackathons, and have won 8 hackathons (yet). I occasionally indulge in competitive programming and am an ICPC regionalist. I'm a FOSS enthusiast, and I love building and contributing to open-source projects. I also enjoy finding bugs and security vulnerabilities in applications and websites."

about = {
    "intro": "I'm Manan Gandhi, a computer engineering student at NMIMS MPSTME. I build backend systems, data pipelines, and developer tools, contribute to open source, and report security vulnerabilities. I intern at IkiQuant Technologies and hold the NISM Series VIII equity derivatives certification. I've won eight hackathons, qualified for the ICPC Amritapuri Regional Contest, and represented NMIMS MPSTME at DD Robocon in Delhi three years in a row. Outside of work, I like tinkering with hardware and playing chess.",
    "sections": [
        {
            "title": "Trading systems",
            "paragraphs": [
                "At IkiQuant Technologies, I research and develop trading strategies, looking for signals that could generate alpha and working out how to execute those strategies in live markets. I built the risk management system that monitors exposure during live trading. I reworked the execution and trade processing paths, reducing strategy execution latency by 15× across all strategies, and improved throughput in the market data and options Greeks pipelines by 3×.",
                "At Sykes and Ray Equities, I automated trading workflows using Python, OpenAlgo, and the Zerodha Kite API. I also automated post-market data processing, which cut traders’ manual effort on that workflow by 90%.",
                "While using OpenAlgo, I found a critical bug in its Zerodha connector and contributed a fix. The maintainer publicly recognized the contribution."
            ]
        },
        {
            "title": "Hackathons",
            "paragraphs": [
                "I've won eight hackathons, and they're one of my favorite ways to spend a weekend. I enjoy throwing around ideas with a team, figuring out what we can actually build in the time we have, and getting it working well enough to put it in someone else's hands. The deadline forces me to make decisions quickly and spend time on the parts that make the demo work.",
                "At Mobile Architecture Lab 4 (MAL 4), my team took first place with a design for a clinic booking system. We documented our architecture decisions, worked through how to prevent double bookings, and built a mobile prototype to demonstrate the booking flow.",
                "We won first place at CodeForge 2026 with OpenQuant, a NIFTY options terminal we built in five hours. It let users explore option chains and backtest multi-leg strategies. At ReCode 2026, my team placed second in the Full Stack track with FormBar, a form builder that lets people answer questions directly in WhatsApp.",
                "Our team reached the Open Category semifinals at 100x Buildathon 2.0 with Adeon, a toolkit for developers that brings documentation generation and pull request analysis into one place. In Bengaluru, we got to show the product to developers and get feedback on how it could fit into their work.",
                "I also enjoy competitive programming and qualified for the ICPC Amritapuri Regional Contest."
            ]
        },
        {
            "title": "Certifications",
            "paragraphs": [
                "NISM Series VIII – Equity Derivatives Certification (National Institute of Securities Markets)"
            ]
        },
        {
            "title": "Things I've built",
            "paragraphs": [
                "IntelliAnnounce helps traders follow Indian market disclosures in real time. It filters announcements for relevance, uses AI to condense the important ones into short summaries, and reads them aloud so traders can keep their eyes on their trading screens.",
                "More than 200 people have used Online IDE to practice coding. Learners can write Python, C, C++, or Java in the browser, run code against sample or custom inputs, and submit solutions for grading against hidden tests. Each run uses an isolated Docker container, and learners can get hints based on the code they've written.",
                "OpenQuant is a NIFTY options dashboard I worked on with my team. Users can compare calls and puts by strike, inspect Greeks and implied volatility, and use charts to spot changes in open interest and trading volume. The strategy lab lets them combine multiple option legs, see how the payoff changes with the underlying price, and backtest trades against historical data.",
                "FluxGate takes an app from a GitHub repository to a server you manage. After linking a repository, you can choose the branch and project directory to deploy. A GitHub webhook triggers a rebuild when code is pushed, and live logs and build failure alerts help you diagnose a deployment.",
                "My team and I created FormBar as a shared workspace for turning a draft into a published form. Teams can generate a draft with AI, manage access by role, and embed forms on their own websites. Respondents can answer questions through a WhatsApp conversation. It placed second at ACM MPSTME ReCode 2026.",
                "I built the app, website, and backend for Save Birds, an NGO that handles more than 30 bird rescue cases per day in Kandivali, Mumbai. The dashboard gives the team a place to monitor active rescues and follow cases through rehabilitation.",
                "MPSTME OnTrack gives students one place to keep their class schedules and details on their phones. It has more than 1,500 combined downloads across the App Store and Google Play.",
                "Campus clubs use MPSTME.pics to organize event photos into albums and choose which galleries to share publicly. The backend stores the images in S3 and uses Redis for caching.",
                "I published cloudflare_ai, a Dart package that gives Dart and Flutter developers a client for Cloudflare Workers AI. It provides interfaces for text generation, chat, summarization, translation, classification, and image generation.",
                "DockerSensei lets teams manage shared Docker containers with access based on their roles. The dashboard shows live logs and resource stats, and authorized users can start, stop, or restart containers. An audit log records who performed each action."
            ]
        },
        {
            "title": "Security disclosures",
            "paragraphs": [
                "At Unstop, I reported a broken access control issue (IDOR) that exposed submissions across the platform’s hackathons, hiring challenges, and internships, including sensitive applicant information.",
                "At Matiks, I reported a privacy issue that allowed user email addresses to be enumerated.",
                "At IICPC, I reported an exposure that affected the entire Quantfest 2026 user database."
            ]
        },
        {
            "title": "Robotics",
            "paragraphs": [
                "I represented NMIMS MPSTME at DD Robocon in Delhi in 2023, 2024, and 2025. I wrote software that ran on the robots, automated robot tasks, and worked on detecting and tracking objects. I also built physics simulations to model robot behavior and test ideas before trying them on hardware."
            ]
        },
        {
            "title": "Away from the keyboard",
            "paragraphs": [
                "I like tinkering with hardware and playing on Chess.com and Matiks. Feel free to challenge me to a game."
            ]
        }
    ]
}

links = """Website - https://manan.cloud
Resume - https://manan.cloud/resume
Blog - https://manan.cloud/blog/portfolio-over-terminal
GitHub - https://github.com/MananGandhi1810
X - https://x.com/MananGandhi1810
Instagram - https://instagram.com/manan.py
LinkedIn - https://linkedin.com/in/manangandhi1810
Matiks - https://www.matiks.in/profile/manangandhi1810
Chess.com - https://www.chess.com/member/manan181006"""

projects = [
    {
        "projectName": "IntelliAnnounce",
        "projectDescription": "IntelliAnnounce filters important Indian market announcements and delivers concise AI-generated summaries as speech, so traders can stay focused on executing the trade instead of monitoring the screen.",
        "projectTechnologies": [
            "Next.js",
            "Express.js",
            "Socket.io",
            "Redis",
            "PostgreSQL",
            "Docker",
            "Drizzle ORM"
        ],
        "link": "https://intelliannounce.manan.cloud",
        "repo": ""
    },
    {
        "projectName": "LeetCode Clone",
        "projectDescription": "A platform to practice logic-based programming questions. Supports multiple languages (Python, Java, C, C++).",
        "projectTechnologies": [
            "Express.js",
            "React.js",
            "PostgreSQL",
            "Redis",
            "Docker",
            "Prisma ORM",
            "Shadcn/UI",
            "Azure"
        ],
        "link": "https://code.manan.cloud/",
        "repo": "https://github.com/MananGandhi1810/online-ide"
    },
    {
        "projectName": "MPSTME OnTrack",
        "projectDescription": "MPSTME OnTrack helps students store their schedule and class details. Currently has 1500+ downloads on Play Store and App Store combined.",
        "projectTechnologies": [
            "Flutter",
            "Google Play Store",
            "Apple App Store"
        ],
        "link": "https://ontrack.mpstme.dev/",
        "repo": ""
    },
    {
        "projectName": "Save Birds Admin Dashboard",
        "projectDescription": "Admin dashboard for the Save Birds NGO, allowing for easy management and monitoring of bird rescue and rehabilitation efforts. Developed the app, website and backend, which supports 30+ bird cases per day in Kandivali, Mumbai.",
        "projectTechnologies": [
            "React.js",
            "Express.js",
            "MySQL",
            "Docker",
            "Oracle Cloud Infrastructure",
            "Redis",
            "Prisma ORM",
            "Flutter",
            "OneSignal"
        ],
        "link": "",
        "repo": ""
    },
    {
        "projectName": "Chess",
        "projectDescription": "A scalable chess game playable by multiple users at the same time.",
        "projectTechnologies": [
            "Flutter",
            "Express.js",
            "Socket.io",
            "PostgreSQL",
            "Redis",
            "Docker",
            "Prisma ORM",
            "Azure"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/online-chess"
    },
    {
        "projectName": "FluxGate",
        "projectDescription": "Self-hostable deployment platform to deploy GitHub repos to self-hosted servers; includes natural-language deploy option. Winner — Best use of Gemini API at HackThisFall Virtual 2024.",
        "projectTechnologies": [
            "Express.js",
            "Next.js",
            "Docker",
            "PostgreSQL",
            "Prisma ORM",
            "Redis",
            "Gemini 1.5 Flash",
            "Shadcn/UI"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/FluxGate"
    },
    {
        "projectName": "Adeon",
        "projectDescription": "An open source developer microtools platform designed to streamline and enhance the software development lifecycle using AI. Features include AI-powered Code Documentation Generation, Pull Request Analysis, Vulnerability Scanning, Development Environment Provisioning and CI/CD triggered Deployments.",
        "projectTechnologies": [
            "Express.js",
            "Next.js",
            "Docker",
            "PostgreSQL",
            "Prisma ORM",
            "Redis",
            "Gemini 1.5 Flash",
            "Shadcn/UI"
        ],
        "link": "https://adeon.me/",
        "repo": "https://github.com/MananGandhi1810/Adeon"
    },
    {
        "projectName": "MPSTME.pics",
        "projectDescription": "A platform for MPSTME students to share and explore event photos.",
        "projectTechnologies": [
            "Next.js",
            "Express.js",
            "PostgreSQL",
            "AWS S3",
            "Docker",
            "Drizzle ORM"
        ],
        "link": "https://mpstme.pics/",
        "repo": "https://github.com/KartikJain14/mpstme.pics"
    },
    {
        "projectName": "Automated Interview Platform",
        "projectDescription": "Interview simulation platform that provides feedback and scoring to help users improve. Built for Smart India Hackathon 2024.",
        "projectTechnologies": [
            "Express.js",
            "Next.js",
            "MongoDB",
            "Gemini 1.5 Flash",
            "Python",
            "Apache Kafka",
            "Redis",
            "Docker"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/Vichaar-Manthan-SIH-2024"
    },
    {
        "projectName": "SKVJUM: A Community App",
        "projectDescription": "A community app for the members of Shree Khambhat Vishashrimali Jain Upnagar Mandal.",
        "projectTechnologies": [
            "Flutter",
            "Flask",
            "MongoDB",
            "AWS",
            "Google Play Store"
        ],
        "link": "https://play.google.com/store/apps/details?id=com.skvjum.skvjum_app",
        "repo": ""
    },
    {
        "projectName": "OpenQuant",
        "projectDescription": "An open source data dashboard with AI-powered insights, visualizations, strategy backtesting and more for the stock market. Winner of FOSS Club MPSTME CodeForge 2026 Hackathon.",
        "projectTechnologies": [
            "FastAPI",
            "Next.js",
            "Docker",
            "SQLite",
            "Redis",
            "OpenRouter"
        ],
        "link": "",
        "repo": "https://github.com/Neurotechh/CodeForge"
    },
    {
        "projectName": "FormBar",
        "projectDescription": "An open source Google Forms/Tally.so alternative with AI-powered form generation, realtime collaboration and WhatsApp-based form filling options. Runner up at ACM MPSTME ReCode 2026 Hackathon.",
        "projectTechnologies": [
            "FastAPI",
            "Next.js",
            "Docker",
            "PostgreSQL",
            "Redis",
            "MongoDB",
            "Gemini 3.0 Flash"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/FormBar"
    },
    {
        "projectName": "BrainyBox",
        "projectDescription": "An edutainment platform that helps students learn concepts in an interactive way. 1st runner up at IET Hack n Code, MPSTME.",
        "projectTechnologies": [
            "Express.js",
            "Flutter",
            "Docker",
            "Firebase",
            "Google Maps API"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/BinaryBandits-HnC-2024"
    },
    {
        "projectName": "DreamScale",
        "projectDescription": "AI-powered personal startup advisor guiding solo founders through each stage of their journey. Developed at Cyber Cypher 4.0 Round 1.",
        "projectTechnologies": [
            "Flask",
            "React.js",
            "Gemini 2.0 Flash",
            "Docker",
            "Shadcn/UI",
            "TLDraw",
            "SerpAPI",
            "MongoDB"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/DreamScale"
    },
    {
        "projectName": "HomeConnect",
        "projectDescription": "HomeConnect — a project built to demo full-stack features and collaboration (details in linked repo).",
        "projectTechnologies": [
            "Flask",
            "React.js",
            "Gemini 2.0 Flash",
            "Docker",
            "Shadcn/UI",
            "TLDraw",
            "SerpAPI",
            "MongoDB"
        ],
        "link": "",
        "repo": "https://github.com/ItsSpirax/Cyber-Cypher-4.0-Finals"
    },
    {
        "projectName": "YetiCode",
        "projectDescription": "Web application to reduce development time and bugs. Winner at Datathon 3.0 by Analytika MPSTME.",
        "projectTechnologies": [
            "Next.js",
            "TailwindCSS",
            "Express.js",
            "Flask",
            "GitHub API",
            "Gemini 2.0 Flash",
            "PostgreSQL",
            "Prisma ORM",
            "Resend API",
            "Docker"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/YetiCode"
    },
    {
        "projectName": "DockerSensei",
        "projectDescription": "Docker container management system for managing and monitoring containers across servers.",
        "projectTechnologies": [
            "Node.js",
            "Docker",
            "Next.js",
            "Express.js",
            "PostgreSQL"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/dockersensei"
    },
    {
        "projectName": "LLM Breakout",
        "projectDescription": "The classic Breakout game with a twist of Generative AI. Runner up for Most Fun Project in Supabase Launch Week 15 Hackathon.",
        "projectTechnologies": [
            "React.js",
            "FastAPI",
            "Supabase",
            "Gemini 2.5 Flash"
        ],
        "link": "https://lw15.akshaykripalani.tech/",
        "repo": "https://github.com/akshaykripalani/supahack-lw15"
    },
    {
        "projectName": "AdGen",
        "projectDescription": "Platform for competitive intelligence, market analysis and social sentiment tracking across channels. Built at Level Supermind Hackathon.",
        "projectTechnologies": [
            "Next.js",
            "FastAPI",
            "LangChain",
            "AstraDB",
            "FireCrawl",
            "SerpAPI",
            "YouTube Comments API",
            "YT-dlp",
            "Auth0",
            "Gemini 2.0 Flash",
            "Reddit API",
            "Docker"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/level-supermind-hackathon-2025"
    },
    {
        "projectName": "cloudflare_ai (Dart)",
        "projectDescription": "A Dart library for using Cloudflare Workers AI to perform various AI-based operations.",
        "projectTechnologies": [
            "Dart",
            "Cloudflare"
        ],
        "link": "https://pub.dev/packages/cloudflare_ai",
        "repo": "https://github.com/MananGandhi1810/cloudflare-ai-dart"
    },
    {
        "projectName": "Conversify",
        "projectDescription": "An app to help people discover others across domains to build projects together. Built during a 24-hour hackathon.",
        "projectTechnologies": [
            "Flutter",
            "Firebase"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/Verbal-Virtuosos-Debate-a-thon"
    },
    {
        "projectName": "Stock Market Game",
        "projectDescription": "A realtime online multiplayer game simulating a stock market.",
        "projectTechnologies": [
            "Flutter",
            "Node.js",
            "Socket.io",
            "Express.js"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/StockMarketGame"
    },
    {
        "projectName": "ElectricVehicles Website",
        "projectDescription": "A website to help people make informed decisions when buying electric vehicles.",
        "projectTechnologies": [
            "Python",
            "Flask",
            "HTML",
            "CSS",
            "JavaScript"
        ],
        "link": "",
        "repo": "https://github.com/MananGandhi1810/FooBar-Electric-Vehicle-CyberCypher-Hackathon"
    }
]

languages = [
    "C",
    "C++",
    "Python",
    "Dart",
    "Kotlin",
    "JavaScript",
    "HTML",
    "CSS",
    "Bash",
]

librariesAndFrameworks = [
    "Socket.io",
    "Drizzle ORM",
    "LangChain",
    "TLDraw",
    "Flutter",
    "Django",
    "Flask",
    "FastAPI",
    "Node.js",
    "Express.js",
    "React.js",
    "React Router",
    "React Native",
    "Next.js",
    "Arduino",
    "Pandas",
    "Numpy",
    "Scikit-Learn",
    "Jetpack Compose",
    "OpenCV",
    "Bootstrap",
    "TailwindCSS",
    "Prisma ORM",
    "Shadcn/UI",
]

tools = [
    "VSCode",
    "Android Studio",
    "Vim",
    "Neovim",
    "Windows",
    "Pop!_OS",
    "Ubuntu",
    "Raspberry Pi",
    "Play Console",
    "App Store Connect",
    "Postman",
    "Git",
    "GitHub",
    "Docker",
    "GitHub Actions",
    "Netlify",
    "MongoDB",
    "PostgreSQL",
    "Redis",
    "Apache Kafka",
    "Google Colab",
    "Jupyter",
    "Cloudflare",
    "AWS",
    "Azure",
    "ClickHouse",
    "Firebase",
    "Supabase",
    "Appwrite",
    "Figma",
    "Adobe Photoshop",
    "Google Play Store",
    "Apple App Store",
    "MySQL",
    "Oracle Cloud Infrastructure",
    "OneSignal",
    "Gemini 1.5 Flash",
    "AWS S3",
    "SQLite",
    "OpenRouter",
    "Gemini 3.0 Flash",
    "Google Maps API",
    "Gemini 2.0 Flash",
    "SerpAPI",
    "GitHub API",
    "Resend API",
    "Gemini 2.5 Flash",
    "AstraDB",
    "FireCrawl",
    "YouTube Comments API",
    "YT-dlp",
    "Auth0",
    "Reddit API",
]

experience = [
    {
        "title": "Mid Frequency Trading Intern",
        "company": "IkiQuant Technologies",
        "period": "March 2026 — Present",
        "description": ""
    },
    {
        "title": "Software Development Intern",
        "company": "Sykes and Ray Equities",
        "period": "May 2025 — July 2025",
        "description": "Built an automated trading system using Python, OpenAlgo, and Zerodha APIs to execute strategies and manage orders programmatically.\nContributed to OpenAlgo, fixing a critical bug in the Zerodha Websockets Module.\nDeveloped automation scripts to streamline traders' day-to-day workflows and end-of-day data processing, reducing manual effort and improving data reliability."
    }
]

banner_text = """

███╗   ███╗ █████╗ ███╗   ██╗ █████╗ ███╗   ██╗ ██████╗  █████╗ ███╗   ██╗██████╗ ██╗  ██╗██╗
████╗ ████║██╔══██╗████╗  ██║██╔══██╗████╗  ██║██╔════╝ ██╔══██╗████╗  ██║██╔══██╗██║  ██║██║
██╔████╔██║███████║██╔██╗ ██║███████║██╔██╗ ██║██║  ███╗███████║██╔██╗ ██║██║  ██║███████║██║
██║╚██╔╝██║██╔══██║██║╚██╗██║██╔══██║██║╚██╗██║██║   ██║██╔══██║██║╚██╗██║██║  ██║██╔══██║██║
██║ ╚═╝ ██║██║  ██║██║ ╚████║██║  ██║██║ ╚████║╚██████╔╝██║  ██║██║ ╚████║██████╔╝██║  ██║██║
╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚═════╝ ╚═╝  ╚═╝╚═╝"""

commands = {
    "WHOAMI": "Information about Manan Gandhi",
    "LINKS": "Show website, resume, blog and public profiles",
    "CHAT": "Start a conversation with the chatbot",
    "COMMAND": "List all available commands",
    "HELP": "Get detailed help about commands. Usage: HELP [command]",
    "HELLO": "Hello!",
    "INFO": "Display server information",
    "PROJECTS": "List projects or get details about a specific project",
    "SKILLS": "Display skills categorized by languages, libraries, frameworks, and tools",
    "EXPERIENCE": "Display work experience and internships",
    "RESUME": "Get the link to Manan Gandhi's resume",
    "EXIT": "Exit the terminal session",
}
