"""
Configuration for seniority levels and job function keywords
"""

# Seniority level keywords (case-insensitive matching)
SENIORITY_KEYWORDS = {
    "C-Level": [
        "Chief", "Officer", "CTO", "CIO", "CISO", "CSO", "CAIO", "CDO", "CMO",
        "CEO", "CPO", "CLO", "CRO", "CAO", "CHRO", "CFO"
    ],
    "Vice President": [
        "Executive Vice President", "Senior Vice President", "Area Vice President",
        "Assistant Vice President", "Regional Vice President", "Group Vice President",
        "Vice President", "V.P.", "S.V.P.", "EVP", "SVP", "AVP", "VP"
    ],
    "Director": [
        "Managing Director", "Senior Director", "Executive Director", "Associate Director",
        "Assistant Director", "Regional Director", "Sr. Director", "Director"
    ],
    "Head of": [
        "Senior Principal", "Head of", "Principal", "head"
    ],
    "Manager": [
        "Senior Manager", "Manager"
    ]
}

# Job function keywords (comprehensive keyword lists)
JOB_FUNCTION_KEYWORDS = {
    "IT Infrastructure & Cloud": [
        "IT Infrastructure & Cloud", "CTO", "CIO", "Infrastructure", "Infrastructure Services",
        "Operations", "Service Management", "Chief Information", "Architecture", "IT",
        "Chief Technology Officer", "Technical Operations", "Network Infrastructure",
        "Systems Engineering", "Network & Infrastructure", "Enterprise Infrastructure",
        "Network Operations", "Infrastructure Engineering", "Technology Infrastructure",
        "Data Center Operations", "Technical Infrastructure", "Cloud Platform",
        "Infrastructure Technology", "Systems & Infrastructure", "Systems Integration",
        "Infrastructure Strategy", "Infrastructure Management", "Systems Operations",
        "Cloud & Platform", "Network & Systems", "Cloud Services", "Infrastructure & Cloud",
        "Network Systems", "Information", "Cloud Site Reliability Engineer",
        "Information Systems", "Business Information Systems", "Information Services",
        "Cloud Platform", "Cloud", "Information Officer", "Cloud Architect", "Infrastructure",
        "Technical", "Network Architect", "Platform and Systems", "Senior Network Architect", "I.T."
    ],
    "Cybersecurity": [
        "Cybersecurity", "Information Security", "Cyber Security", "Application Security",
        "Security Officer", "Technology Risk", "Infrastructure Security", "CISO",
        "Threat Intelligence", "IT Security & Compliance", "Infrastructure Security Engineering",
        "CSO", "Cyber Security Risk Oversight", "Information Security Architect",
        "IT Risk Management", "Information Technology & Security", "Data Governance",
        "AI Security", "Security Architecture", "Cloud Security", "Cyber Defense",
        "Security Operations", "Cyber Risk", "Risk & Security", "Compliance & Security",
        "Security Engineering", "Cyber Operations", "Security & Compliance",
        "Information Assurance", "Security Strategy", "Cyber Risk Management",
        "Cyber Intelligence", "Digital Security", "Cyber Threat Management",
        "Enterprise Security", "Security Governance", "Cyber Resilience",
        "Security Innovation", "Cyber Analytics", "Security Technology",
        "Information Protection", "Threat Management", "Cyber Innovation",
        "Cyber Defense Strategy", "Security Operations Center", "Cyber Security Policy",
        "Cyber Strategy", "Security Compliance", "Cyber Operations & Defense",
        "Security & Risk Management", "CyberSecurity Engineer", "Business Information Security",
        "BISO", "Network Security", "Cyber Warfare", "Security", "Security Risk and Governance"
    ],
    "DevOps & Engineering": [
        "DevOps & Engineering", "Engineering", "Platform Engineering", "SRE",
        "Site Reliability Engineering", "DevOps", "Software Engineering", "Solution Architect",
        "Infrastructure Engineering", "Software Architect", "Engineering Operations",
        "Infrastructure & DevOps", "Infrastructure Automation", "DevOps Strategy",
        "Developer Experience", "Engineering Infrastructure", "Release Engineering",
        "DevOps Engineering", "Platform Technology", "System Reliability", "SRE & Platform",
        "Engineering Productivity", "Continuous Integration", "Platform Operations",
        "Platform Innovation", "Platform Strategy", "Engineering Excellence",
        "DevOps Operations", "Engineering Efficiency", "Platform & Infrastructure",
        "DevOps & Platform", "Engineering Platform", "Platform & Operations",
        "Infrastructure Operations", "DevOps & Engineering", "Engineering & Operations",
        "Principal Engineer", "Application Engineer", "Application Development",
        "Enterprise Systems Devops Engineer", "Systems Devops Engineer",
        "Software/Cloud Engineer", "Software Test", "Software Engineer", "Cloud Engineer",
        "Software Engineer Cloud", "Solutions Architect", "Application Officer",
        "Application", "Engineer"
    ],
    "Data & Analytics": [
        "Data & Analytics", "Data Engineering", "Business Intelligence", "Data Management",
        "Analytics Officer", "Data Monetization", "Data Architecture", "Data Quality",
        "Data & Analytics Officer", "Data Integration", "Data Products", "Cloud Engineering",
        "Data Risk & Privacy", "CAO", "Data Science", "Data Analytics & Strategy",
        "Insights & Analytics", "CDO", "Data Strategy", "Analytics",
        "Analytics & Data Science", "Business Analytics", "Data Analyst", "Data Scientist",
        "Data Operations", "Analytics & Insights", "Advanced Analytics",
        "Analytics Engineering", "Data Platform", "Data Innovation", "Predictive Analytics",
        "Data Insights", "Data Intelligence", "Analytics Strategy", "Data Technology",
        "Data Governance", "Analytics Operations", "Data Science & Engineering",
        "Business Intelligence & Analytics", "Data & Insights", "Analytics Innovation",
        "Data & Business Intelligence", "Data Excellence", "Analytical Sciences"
    ],
    "AI / ML": [
        "AI / ML", "Data & AI", "AI", "Cloud and AI Officer", "Data and AI",
        "AI Officer CAIO", "AI Engineering", "CAIO", "AI Technologies", "Gen AI",
        "AI Solutions", "Artificial Intelligence Officer", "AI Strategy", "AI Development",
        "AI & Machine Learning", "AI Infrastructure", "Artificial Intelligence",
        "Machine Learning", "Data Science & AI", "ML Operations", "AI Innovation",
        "AI Research", "AI Products", "AI Platform", "Machine Learning Engineering",
        "AI Technology", "AI Operations", "AI & Analytics", "Artificial Intelligence Research",
        "ML Platform", "AI Applications", "AI Excellence", "AI Systems"
    ],
    "IT Strategy & ENT Architecture": [
        "IT Strategy & ENT Architecture", "Enterprise Architect", "IT Strategy and Operations",
        "Strategy Officer", "Enterprise Architecture", "CSO", "IT Strategy",
        "Technology Strategy", "Technical Strategy", "IT Planning & Strategy",
        "Enterprise Solutions", "Technology Innovation", "Strategic Initiatives",
        "Strategic Technology", "Technology Excellence", "Enterprise Systems",
        "IT Innovation", "Enterprise Integration", "Technology Planning",
        "IT Strategy & Architecture", "IT Strategy & Planning", "Enterprise Technology",
        "Technology Operations Strategy", "IT Business Strategy", "Enterprise Platform Strategy",
        "Technology Roadmap", "IT Strategic Planning", "Enterprise Technology Strategy",
        "Information Technology", "Infrastructure Security Engineering"
    ],
    "IT Governance": [
        "IT Governance", "IT Compliance", "Technology Governance", "Enterprise Data Governance",
        "Information Governance", "AI Governance", "Technology Risk & Compliance",
        "IT Risk & Compliance", "CCO", "CIO", "IT Innovation"
    ],
    "Digital Transformation and Innovation": [
        "Digital Transformation and Innovation", "Digital", "Innovation",
        "Emerging Technology", "Emerging Technologies", "Innovation Officer",
        "Digital Strategy", "Transformation Officer", "Transformation",
        "Digital Transformation", "Digital Modernization", "Digital Innovation",
        "Digital Future", "Innovation Management", "Digital Acceleration",
        "Innovation & Strategy", "Cyber Innovation"
    ],
    "Automation": [
        "Automation", "Automation Engineer", "Engineer Automation",
        "Automation and Controls", "Digital and Automation", "Automation Anywhere",
        "build automation", "cognitive automation", "industrial automation",
        "intelligent automation", "process automation", "smart automation",
        "workflow automation", "IDigital Process Automation", "Digital Process Automation",
        "Intelligent Automation", "Process & Improvement", "Process Quality",
        "process improvement", "process optimization", "process optimisation", "workflow"
    ],
    "Product Management & Development": [
        "Product Management & Development", "Product", "Product Development",
        "Product & Customer Officer", "Product Management", "Product Management and Strategy",
        "Direcror of Product Management and Strategy", "Product Design",
        "Direcror of Product Design", "Product Innovation", "Product & Innovation",
        "Product & Strategy", "Product Analytics", "Product Delivery", "Product Ecosystem",
        "Product Engineering", "Product Excellence", "Product Solutions", "Product Strategy",
        "Product Strategy & Operations", "Product Success", "Product Technology",
        "Product Transformation", "Product Vision", "Product Platform", "Product Portfolio",
        "Platform & Operations"
    ],
    "R&D": [
        "R&D", "Research & Development", "Research", "Scientific Officer",
        "Scientific Research", "Research Programs", "R&D Strategy",
        "Research & Development Officer", "Laboratory", "Innovation & Research",
        "Research Operations", "Development Operations", "R&D Innovation",
        "Research Technology", "Development Technology", "R&D Excellence",
        "Research Strategy", "R&D Operations", "R&D Technology", "Research & Innovation",
        "Development Innovation", "R&D Leadership", "Research Excellence",
        "Development Excellence", "R&D Transformation", "Data Innovation"
    ],
    "Digital Product": [
        "Digital Product", "Digital Product Officer", "Digital Product Management",
        "Digital Experience", "Digital Transformation", "Digital Strategy",
        "Digital Platforms", "Digital Innovation", "Digital Product Strategy",
        "Digital Product Development", "Digital Product Operations", "Digital Product Growth",
        "Digital Product Technology", "Digital Product Excellence", "Digital Product Vision",
        "Digital Product Platform", "Digital Product Solutions", "Digital Product Design",
        "Digital Product Analytics", "Digital Product Marketing", "Digital Product Success",
        "Digital Product Engineering", "Digital Product Planning", "Digital Product Delivery",
        "Digital Product Portfolio", "Digital Product Leadership",
        "Digital Product Transformation", "Digital Product & Strategy"
    ],
    "UX": [
        "UX", "Design Officer", "User Experience", "Design", "UX Design",
        "User Interface Design", "Experience Design", "UX Strategy", "Design Strategy",
        "UX Operations", "UX Innovation", "Experience Strategy", "Design Excellence",
        "UX Excellence", "User Experience Strategy", "Design & UX", "UX & Design",
        "UX Leadership"
    ],
    "Marketing": [
        "Marketing", "CMO", "Marketing Officer", "Growth Officer", "Growth Marketing",
        "Brand Officer", "Marketing Strategy", "Marketing Operations", "Content Marketing",
        "Performance Marketing", "Marketing Analytics", "Marketing Technology",
        "Creative Marketing", "Marketing Innovation", "Marketing Excellence",
        "Marketing Growth", "Marketing Experience", "Marketing & Communications",
        "Marketing & Sales", "Global Marketing", "Regional Marketing",
        "Marketing Transformation", "Field Marketing", "Demand Generation",
        "Customer Marketing", "Customer Acquisition", "Customer Voice"
    ],
    "Digital Marketing": [
        "Digital Marketing", "Digital Marketing Strategy", "Digital Marketing Operations",
        "Digital Customer Acquisition", "Digital Brand Marketing",
        "Digital Performance Marketing", "Digital Marketing Analytics",
        "Digital Marketing Technology", "Digital Marketing Innovation",
        "Digital Content Marketing", "Digital Marketing Excellence",
        "Digital Marketing Experience", "Digital Marketing Transformation",
        "Digital Marketing & Growth", "Digital Marketing & Brand",
        "Digital Marketing & Customer", "Digital Marketing & Strategy",
        "Digital Marketing & Innovation", "Digital Marketing & Analytics",
        "Digital Marketing & Technology", "Digital Marketing & Operations"
    ],
    "Ecommerce": [
        "Ecommerce", "Digital Commerce", "Online Commerce", "Ecommerce Strategy",
        "Ecommerce Operations", "Ecommerce Technology", "Ecommerce Growth",
        "Ecommerce Innovation", "Ecommerce Excellence", "Digital Retail", "Online Retail",
        "Ecommerce & Digital", "Ecommerce Platform", "Ecommerce & Digital Marketing",
        "Ecommerce Leadership", "Ecommerce Business", "Commercial Digital Platforms",
        "Digital Merchandising", "E - Commerce", "Ecommerce Experience",
        "Ecommerce & Operations", "Ecommerce & Innovation"
    ],
    "Customer Experience & Support": [
        "Customer Experience & Support", "Customer", "Customer Success",
        "Customer Success Officer", "Customer Operations", "Customer Support",
        "Customer Service", "Customer Engagement", "Customer Strategy",
        "Customer Innovation", "Customer Excellence", "Customer Technology",
        "Customer Satisfaction", "Customer Journey", "Customer Platform",
        "Customer Solutions", "Customer Care", "Customer Advocacy",
        "Customer Relationship Management", "Customer Value", "Customer Transformation",
        "Customer & Experience", "Customer Operations & Success", "Customer Experience",
        "Customer Engagement Platform", "Customer & Employee Experience", "Experience",
        "Customer Officer", "Customer Voice", "Chief Customer Officer",
        "Customer & Experience Strategy", "Customer Insights", "Customer and Market Research",
        "Consumer Insights", "Consumer & Market Insights", "Consumer Markets",
        "Consumer Platforms", "Personalization", "Direct-to-Consumer", "Consumer Engagement"
    ],
    "Communications": [
        "Communications", "Corporate Communications", "Internal Communications",
        "External Communications", "Public Relations", "Digital Communications",
        "Strategic Communications", "Communications Strategy", "Communications Operations",
        "Communications Innovation", "Global Communications", "Communications Analytics",
        "Communications Transformation", "Crisis Communications", "Employee Communications",
        "Communications & Marketing", "Communications & Brand", "Communications & Public Relations"
    ],
    "Brand": [
        "Brand", "Brand Officer", "Brand Strategy Officer", "Brand Strategy",
        "Brand Innovation", "Brand Excellence", "Brand Experience", "Brand Operations",
        "Brand Technology", "Brand Management", "Brand Leadership", "Global Brand",
        "Brand Portfolio", "Brand Performance", "Brand Insights", "Brand Engagement",
        "Brand & Marketing", "Brand & Communications", "Brand & Strategy",
        "Brand & Innovation", "Brands"
    ],
    "Creative": [
        "Creative", "Experiential", "Creative Producer", "Branded Partnerships",
        "Associate Creative", "Experiential Creative", "Content", "Content & Programming",
        "Content Strategy", "Content Producer", "Creative Services", "Design Leadership"
    ],
    "Event": [
        "Event", "Events", "Event Marketing", "Event Strategy", "Event Operations",
        "Event Innovation", "Event Excellence", "Event Technology", "Corporate Events",
        "Global Events", "Regional Events", "Event Development", "Event Experience",
        "Event Communications", "Event Production", "Event Services", "Event Logistics",
        "Event & Marketing", "Event & Experience", "Event & Strategy", "Event Leadership",
        "Event Transformation", "Event & Communications", "Event & Brand"
    ],
    "Operations": [
        "Operations", "Operating", "Business Officer", "Business Operations",
        "Operations Strategy", "Operations Excellence", "Operations Innovation",
        "Operations Technology", "Operations Analytics", "Operations Transformation",
        "Operations Performance", "Operations Management", "Operations Director",
        "Operations Leadership", "Global Operations", "Manufacturing Operations",
        "Service Operations", "Operations & Strategy", "Operations & Technology",
        "Operations & Innovation", "Operations & Excellence", "Operations & Analytics",
        "Operations & Transformation", "Operations & Performance", "Process & Operations",
        "Process & Strategy", "Process & Technology", "Process & Innovation",
        "Process & Excellence", "Process & Analytics", "Process & Improvement"
    ],
    "Process": [
        "Process", "Business Process Management", "Process Improvement", "Process Excellence",
        "Operational Excellence", "Continuous Improvement", "Business Process Improvement",
        "Process Engineering", "Process Transformation", "Process Strategy",
        "Process Optimization", "Process Innovation", "Process Operations",
        "Process Management", "Process Development", "Process Leadership",
        "Process & Operations", "Process & Strategy", "Process & Technology",
        "Process & Transformation", "Process & Excellence", "Process & Analytics"
    ],
    "Manufacturing": [
        "Manufacturing Systems", "Manufacturing", "Global Manufacturing", "Robotics",
        "Manufacturing Process", "Production Line", "Assembly Line", "Quality Control",
        "Lean Manufacturing", "Human Machine Interface", "production", "robotic systems",
        "smart factory", "quality assurance", "Industry 4.0", "Automation",
        "Advanced Analytics", "Data Center Operations"
    ],
    "Legal & Compliance": [
        "Legal & Compliance", "Legal", "Legal & Compliance Officer", "Compliance",
        "Governance Officer", "Governance", "Ethics", "Privacy", "Regulatory Affairs",
        "Legal Operations", "Legal Strategy", "Legal Technology", "Compliance Operations",
        "Compliance Strategy", "Compliance Innovation", "Compliance Excellence",
        "Legal & Risk", "Legal Leadership", "Legal & Ethics", "CLO", "Corporate Governance",
        "Legal & Regulatory"
    ],
    "Sales": [
        "Sales", "Revenue Officer", "Revenue", "Commercial Officer", "Business Development",
        "Sales Operations", "Sales Strategy", "Sales Excellence", "Sales Innovation",
        "Sales Technology", "Sales Analytics", "Sales Development", "Sales Performance",
        "Sales Growth", "Sales Leadership", "Sales & Marketing", "Sales & Revenue",
        "Sales & Business Development", "Sales & Customer Success", "Sales & Operations",
        "Sales Strategy & Operations", "Sales Excellence & Performance", "Global Sales",
        "Regional Sales", "Enterprise Sales", "CRO", "Sales Technology"
    ],
    "Finance": [
        "Finance", "Financial", "Finance Officer", "Financial Planning & Analysis",
        "Accounting Officer", "Financial Operations", "Financial Strategy",
        "Financial Technology", "Financial Analytics", "Financial Innovation",
        "Financial Excellence", "Financial Transformation", "Financial Controls",
        "Financial Performance", "Treasury", "Accounting", "Financial Reporting",
        "Budget & Planning", "Corporate Finance", "Financial Compliance",
        "Financial Business Partnering", "Financial & Strategy", "Financial & Operations",
        "Financial Leadership", "CAO", "CFO"
    ],
    "Human Resources": [
        "Human Resources", "People Officer", "People & Culture", "Talent Management",
        "HR Operations", "HR Strategy", "HR Technology", "HR Analytics", "HR Innovation",
        "HR Excellence", "People Operations", "People Strategy", "People Technology",
        "People Analytics", "People Innovation", "People Excellence",
        "People Transformation", "HR Business Partnering", "CHRO", "People and Culture",
        "Talent", "Global Talent", "Human Resource", "People", "Enterprise Learning",
        "Learning", "HR", "L&D", "Professional Enablement", "Culture & Talent",
        "People & Organization", "Employee Resource", "Leadership Development", "Coaching",
        "Organisational Development"
    ],
    "Procurement & Supply Chain": [
        "Procurement & Supply Chain", "Procurement", "Supply Chain", "Sourcing Officer",
        "Sourcing", "Logistics Officer", "Logistics", "Supply Chain Strategy",
        "Procurement Strategy", "Procurement Excellence", "Supply Chain Operations",
        "Supply Chain Technology", "Procurement Technology", "Supply Chain Planning",
        "Vendor Management", "Supply Chain Leadership", "Procurement Analytics",
        "Procurement Innovation", "Supply Chain Excellence", "Supply Chain Innovation",
        "Supply Chain Transformation", "Procurement Transformation", "Global Procurement",
        "Strategic Sourcing"
    ],
    "Risk & Business Continuity": [
        "Risk & Business Continuity", "Business Continuity", "Risk Management",
        "Enterprise Risk Officer", "Enterprise Risk", "Risk Strategy", "Risk Innovation",
        "Risk Excellence", "Risk Operations", "Risk Technology", "Business Continuity Strategy",
        "Business Continuity Innovation", "Business Continuity Excellence",
        "Business Continuity Operations", "Business Continuity Technology", "Risk",
        "Enterprise Resilience", "Risk Assessment", "Operational Risk", "Strategic Risk"
    ],
    "Sustainability & ESG": [
        "Sustainability & ESG", "Sustainability", "ESG Officer", "ESG", "Environmental",
        "Environmental Affairs", "Sustainability Strategy", "Sustainability Innovation",
        "Sustainability Excellence", "Sustainability Operations", "ESG Strategy",
        "ESG Innovation", "ESG Excellence", "ESG Operations", "ESG Technology",
        "ESG Analytics", "ESG Transformation", "Environmental Strategy", "Climate Strategy",
        "Corporate Sustainability", "Social Impact", "ESG Reporting",
        "Sustainability Leadership", "ESG Leadership", "Sustainability Technology"
    ]
}
