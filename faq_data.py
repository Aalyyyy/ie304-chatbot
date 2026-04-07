"""
Custom FAQ dataset for METU-IE Summer Practice chatbot.
Contains frequently asked questions and answers compiled from student experience.
"""

FAQ_DATA = [
    {
        "question": "What is IE 300?",
        "answer": (
            "IE 300 is the first mandatory summer practice course for Industrial Engineering "
            "students at METU. Students must complete a minimum of 20 working days in a "
            "manufacturing or production environment. It is typically done after the 3rd year "
            "(after completing at least 6 semesters)."
        ),
    },
    {
        "question": "What is IE 400?",
        "answer": (
            "IE 400 is the second mandatory summer practice course for Industrial Engineering "
            "students at METU. Students must complete a minimum of 20 working days in a "
            "service, management, or engineering project environment. It is typically done "
            "after the 4th year."
        ),
    },
    {
        "question": "What are the requirements for IE 300 summer practice?",
        "answer": (
            "For IE 300, you must: (1) Have completed at least 6 semesters of the IE program, "
            "(2) Work in a manufacturing/production facility for at least 20 working days, "
            "(3) Submit the required documents including the application form, company "
            "acceptance letter, and internship report. The practice must be done in a "
            "company relevant to industrial engineering."
        ),
    },
    {
        "question": "What are the requirements for IE 400 summer practice?",
        "answer": (
            "For IE 400, you must: (1) Have completed IE 300, (2) Have completed at least "
            "8 semesters of the IE program, (3) Work for at least 20 working days in a "
            "service, management, or industrial engineering project setting, (4) Submit "
            "required documentation and a detailed internship report."
        ),
    },
    {
        "question": "How do I apply for summer practice?",
        "answer": (
            "To apply for summer practice: (1) Find an eligible company and get an acceptance "
            "letter, (2) Fill in the online application form on the IE department's summer "
            "practice portal (sp-ie.metu.edu.tr), (3) Submit the required documents before "
            "the deadline, (4) Wait for department approval, (5) Once approved, you can "
            "start your internship on the agreed date."
        ),
    },
    {
        "question": "What documents do I need for summer practice application?",
        "answer": (
            "Required documents typically include: (1) Completed application form (downloaded "
            "from the portal), (2) Company acceptance / confirmation letter signed by the "
            "company supervisor, (3) SGK (social security) insurance form, (4) Student "
            "certificate from the METU registrar, (5) Internship agreement form. Check the "
            "official portal for the most up-to-date document list."
        ),
    },
    {
        "question": "When are the summer practice application deadlines?",
        "answer": (
            "Application deadlines vary each year. Generally, applications open in April-May "
            "for summer internships. Check the official METU-IE Summer Practice website at "
            "https://sp-ie.metu.edu.tr/en for the exact deadlines for the current academic year."
        ),
    },
    {
        "question": "Can I do my summer practice abroad?",
        "answer": (
            "Yes, it is possible to do summer practice abroad. The company must meet the "
            "eligibility criteria for the corresponding practice (IE 300 or IE 400). You "
            "still need to complete all required paperwork and get department approval. "
            "Contact the IE department coordinator for guidance on international internships."
        ),
    },
    {
        "question": "What kind of companies are eligible for IE 300?",
        "answer": (
            "For IE 300, the company must be engaged in manufacturing or production activities. "
            "Examples include factories, production facilities, and manufacturing plants. "
            "Pure service companies or offices are generally not eligible for IE 300 but "
            "may be accepted for IE 400."
        ),
    },
    {
        "question": "What kind of companies are eligible for IE 400?",
        "answer": (
            "For IE 400, eligible companies include service companies, management consulting "
            "firms, logistics companies, hospitals, banks, IT companies with engineering "
            "projects, and any organization where industrial engineering principles are applied. "
            "Manufacturing companies are also acceptable for IE 400."
        ),
    },
    {
        "question": "How do I write the summer practice report?",
        "answer": (
            "The internship report should describe the company, your role and tasks, the "
            "industrial engineering concepts you observed or applied, and your personal "
            "learnings. It typically includes: company introduction, department descriptions, "
            "detailed work done during each week, analysis of processes, and conclusions. "
            "Follow the report format provided by the IE department on the portal."
        ),
    },
    {
        "question": "What happens if my summer practice application is rejected?",
        "answer": (
            "If your application is rejected, you will typically receive feedback explaining "
            "the reason (e.g., ineligible company, missing documents). You can reapply with "
            "a different company or correct the issues identified. Contact the department "
            "coordinator for clarification if needed."
        ),
    },
    {
        "question": "Who is the summer practice coordinator?",
        "answer": (
            "The summer practice coordinator changes periodically. Check the official "
            "METU-IE Summer Practice website (https://sp-ie.metu.edu.tr/en) for the "
            "current coordinator's name and contact information."
        ),
    },
    {
        "question": "Do I get paid during summer practice?",
        "answer": (
            "METU is required to provide SGK (social security) coverage for students during "
            "their internship. Whether you receive a salary or stipend depends on the company "
            "— some companies pay interns and others do not. The minimum legal requirement "
            "is SGK coverage. Negotiate compensation directly with the company."
        ),
    },
    {
        "question": "Can I do summer practice during the academic semester?",
        "answer": (
            "Summer practices are generally expected to be completed during summer break "
            "(outside of the academic semester). In exceptional cases, part-time internships "
            "during the semester may be allowed with department approval, but the standard "
            "expectation is full-time summer internship. Check with the coordinator."
        ),
    },
    {
        "question": "How many days does summer practice take?",
        "answer": (
            "Both IE 300 and IE 400 require a minimum of 20 working days (approximately "
            "4 weeks) of full-time internship. Weekends and public holidays do not count "
            "toward the 20 days."
        ),
    },
    {
        "question": "Is there an exemption from summer practice?",
        "answer": (
            "Students who have relevant work experience may apply for an exemption from "
            "summer practice. The work experience must be equivalent to the internship "
            "requirements. Supporting documents (employment contract, reference letter, "
            "job description) must be submitted for evaluation by the department committee."
        ),
    },
    {
        "question": "When will I know if my practice is approved?",
        "answer": (
            "Approval timelines vary. Generally, the department reviews applications within "
            "a few weeks of submission. You will be notified via email or through the "
            "student portal. Make sure to submit well before your planned start date to "
            "allow time for review."
        ),
    },
]


def get_faq_as_text() -> str:
    """Return all FAQs as a single formatted text for context."""
    lines = ["FREQUENTLY ASKED QUESTIONS ABOUT METU-IE SUMMER PRACTICE\n"]
    for i, item in enumerate(FAQ_DATA, 1):
        lines.append(f"Q{i}: {item['question']}")
        lines.append(f"A{i}: {item['answer']}")
        lines.append("")
    return "\n".join(lines)


def search_faq(query: str, top_k: int = 3) -> list:
    """Simple keyword-based FAQ search."""
    query_words = set(query.lower().split())
    scored = []
    for item in FAQ_DATA:
        text = (item["question"] + " " + item["answer"]).lower()
        score = sum(1 for word in query_words if word in text)
        if score > 0:
            scored.append((score, item))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:top_k]]
