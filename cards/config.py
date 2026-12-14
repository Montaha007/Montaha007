"""All the words on the cards live here."""
USER = "Montaha007"
NAME = "MONTAHA"
KICKER = "VARIANT M-007 · ENSI BRANCH, TUNISIA"
ROLE = "Computer science engineering student"
TAGLINE = ["I build AI systems and full-stack apps,", "burdened with glorious deadlines."]
BADGE = "OPEN TO A PFE INTERNSHIP"
BUTTONS = [("linkedin", "Contact me", True), ("repos", "All projects")]

FILE_TITLE = "VARIANT ARCHIVE · CASE M-007"
FILE = [
    ("VARIANT", "Montaha Mattoussi"),
    ("ORIGIN", "ENSI, Tunisia"),
    ("SEEKING", "End-of-study internship (PFE)"),
    ("FIELDS", "AI / machine learning · full-stack development"),
    ("POWERS", "AI agents, RAG, computer vision, web platforms"),
    ("CRIME", "Opening a new branch for every idea"),
]

PROJECTS = [
    dict(id="pcd", wide=True, rune="dagaz", label="BRANCH 01 · AI AGENTS + RAG", title="Sleep & Wellness AI",
         text="Tracks sleep, habits and mood, flags insomnia risk, and suggests a daily plan. CrewAI agents combine ML models with Qdrant vector search and a Neo4j knowledge graph.",
         stack=["Django REST", "React", "CrewAI", "Qdrant", "Neo4j", "scikit-learn"]),
    dict(id="terranova", rune="jera", label="BRANCH 02 · AGRITECH", title="TerraNova",
         text="A smart-farming platform: draw your fields on an interactive map and detect plant diseases from photos.",
         stack=["YOLO", "FastAPI", "Django", "React"]),
    dict(id="smartfarm", rune="kenaz", label="BRANCH 03 · COMPUTER VISION", title="Smart Farm Watcher",
         text="Watches farm cameras for fire and sends live alerts to a map dashboard.",
         stack=["YOLO", "Django", "Redis", "WebSockets"]),
    dict(id="adoptipattes", rune="berkano", label="BRANCH 04 · FULL-STACK", title="AdoptiPattes",
         text="A community platform for pet adoption, stray-animal reports and advice.",
         stack=["Spring Boot", "Angular", "MySQL", "Docker"]),
    dict(id="payments", rune="fehu", label="BRANCH 05 · HACKATHON ML", title="Payment Recommender",
         text="Ranks payment methods by their chance of success, mixing ML models with business rules.",
         stack=["Python", "XGBoost", "LightGBM"]),
]

POSTER = dict(kicker="A REMINDER FROM THE CLOCK", line1="Time is ticking.", line2="Hire this variant.",
              body=["Open to a PFE internship in AI,", "machine learning or full-stack."], cta="Contact me")

STACK_TITLE = "Sorcery & Skills"
STACK = [
    ("LANGUAGES", ["Python", "Java", "TypeScript", "JavaScript"]),
    ("AI / ML", ["CrewAI", "RAG", "YOLO", "PyTorch", "scikit-learn", "XGBoost", "CTGAN"]),
    ("WEB", ["Django", "FastAPI", "Spring Boot", "React", "Angular"]),
    ("DATA", ["PostgreSQL", "MySQL", "Qdrant", "Neo4j", "Redis"]),
    ("DEVOPS", ["Docker", "Kubernetes", "Jenkins", "Ansible"]),
]
