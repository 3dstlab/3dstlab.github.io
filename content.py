"""Public-facing content for the 3DST laboratory website."""

RESEARCH = [
    {
        "id": "stellarator",
        "group_label": "Stellarator",
        "title": "Stellarator Optimization & Analysis",
        "summary": "Optimize three-dimensional magnetic configurations and coils, then test how well they confine plasma.",
        "overview": (
            "We design stellarators that can access multiple optimized equilibria, allowing direct comparisons "
            "between different magnetic configurations. Our work connects boundary and coil optimization with "
            "stability analysis, nonlinear magnetohydrodynamics (MHD), neoclassical transport, and 3D beam tracing."
        ),
        "topics": ["Quasi-symmetry", "3D equilibrium", "Coil optimization", "Neoclassical transport"],
        "description": (
            "A stellarator uses three-dimensional magnetic fields to confine plasma. We co-design the plasma boundary "
            "and external coils to limit particle and heat losses while meeting stability and engineering constraints. "
            "A flexible stellarator concept would allow multiple optimized configurations to be compared in one device."
        ),
        "focus": [
            (
                "Equilibrium and coil design",
                "We use DESC and VMEC to calculate 3D equilibria and FOCUS and REGCOIL to optimize coil geometry "
                "and currents. By varying the plasma boundary between quasi-axisymmetric, quasi-helical, and "
                "quasi-isodynamic targets, we test how sensitive confinement is to changes in shaping. A computational "
                "comparison found that some intermediate shapes also had low neoclassical transport.",
            ),
            (
                "Stability at finite pressure",
                "We extend perturbed-equilibrium methods to evaluate how 3D equilibria respond to small distortions "
                "and develop 3D DCON and GPEC tools for stability and plasma-response analysis. Nonlinear M3D-C1 "
                "simulations help us study finite-pressure equilibria and the conditions under which magnetic islands form.",
            ),
            (
                "Transport and heating",
                "We use FORTEC-3D to predict neoclassical particle and heat transport, accounting for radial electric "
                "fields and particle orbits that span multiple magnetic surfaces. We are also developing 3D beam "
                "tracing to assess how waves propagate and deposit power in stellarator geometry.",
            ),
        ],
        "reading": [("Quasisymmetry under boundary variation", "https://doi.org/10.1088/1361-6587/adf6e1")],
    },
    {
        "id": "3d-physics",
        "group_label": "3D Tokamak",
        "title": "3D Tokamak Physics",
        "summary": "Investigate how non-axisymmetric fields change plasma equilibrium, stability, and transport.",
        "overview": (
            "We combine modeling and experimental analysis to diagnose intrinsic error fields and study "
            "the plasma response to applied magnetic perturbations. We use tools such as M3D-C1 to examine "
            "field penetration and magnetic island formation, and optimize 3D coils for controlling MHD activity."
        ),
        "topics": ["Error fields", "Resonant magnetic perturbations", "Magnetic islands", "3D MHD"],
        "description": (
            "Small departures from magnetic symmetry can change stability and transport in a tokamak. We combine "
            "plasma-response calculations with measurements from KSTAR to distinguish the effects of intrinsic error "
            "fields from those of deliberately applied resonant magnetic perturbations (RMPs)."
        ),
        "focus": [
            (
                "Diagnosing intrinsic error fields",
                "Small imperfections in the magnetic system introduce fields that can slow plasma rotation and lock "
                "a mode. In KSTAR, we used profile measurements during field penetration to revise the estimated "
                "intrinsic error field and cross-checked its direction with a rotating applied perturbation.",
            ),
            (
                "Field penetration and magnetic islands",
                "Using magnetohydrodynamic (MHD) simulations such as M3D-C1, we examine when the plasma screens an "
                "applied field and when it penetrates and produces magnetic islands. We study how islands modify "
                "transport and interact with neoclassical tearing modes.",
            ),
            (
                "Edge control with 3D coils",
                "We optimize currents in external coils to shape the response across the plasma radius. Collaborative "
                "KSTAR experiments demonstrated an edge-localized 3D response with a reduced core response, a route "
                "to controlling edge-localized modes while limiting unwanted effects on the core.",
            ),
        ],
        "reading": [
            ("KSTAR error-field assessment", "https://doi.org/10.1088/1741-4326/aeac69"),
            ("Experiments on edge-localized 3D response", "https://www.nature.com/articles/s41467-024-45454-1"),
        ],
    },
    {
        "id": "reactor-design",
        "group_label": "Design",
        "title": "Fusion Reactor Design",
        "summary": "Connect plasma physics with engineering design through integrated modeling and experimental data.",
        "overview": (
            "We develop automated analysis for the Versatile Experiment Spherical Torus (VEST) and use "
            "free-boundary equilibrium calculations to study compact tokamaks. We also apply system-level "
            "modeling, including FUSE, to inform the design of future fusion devices such as K-DEMO."
        ),
        "topics": ["Integrated modeling", "Spherical tokamaks", "VEST", "K-DEMO"],
        "description": (
            "A fusion reactor design must reconcile plasma performance with the constraints of the device that "
            "produces it. We use data from the Versatile Experiment Spherical Torus (VEST) to study how real "
            "tokamaks operate, and apply equilibrium, stability, and systems models to candidate reactor designs."
        ),
        "focus": [
            (
                "From VEST diagnostics to stability analysis",
                "We helped build an automated platform that stores VEST data in the Integrated Modelling and Analysis "
                "Suite (IMAS) format. It connects diagnostic processing to equilibrium reconstruction, kinetic profile "
                "fitting, and stability analysis. In the discharges studied, current-driven modes set the main stability limits.",
            ),
            (
                "Operating limits of compact tokamaks",
                "Free-boundary equilibrium calculations solve for the plasma shape together with the fields applied by "
                "the coils. We use these models to compare candidate configurations and assess how shaping, coil fields, "
                "and stability constraints affect the range of accessible operating conditions.",
            ),
            (
                "System studies for K-DEMO",
                "We use the Fusion Synthesis Engine (FUSE) to study how plasma assumptions affect the design of K-DEMO, "
                "a conceptual fusion pilot plant. Alongside those system studies, equilibrium and stability calculations "
                "screen candidate operating scenarios for kink, ballooning, and tearing instabilities.",
            ),
        ],
        "reading": [
            ("The IMAS analysis platform for VEST", "https://doi.org/10.1088/1361-6587/ae1b6a"),
            (
                "K-DEMO operating-window study (IAEA FEC)",
                "https://conferences.iaea.org/event/392/papers/36369/files/13600-_2025FEC_Accessing_Stable_Operational_Windows_in_K_DEMO__A_Stability_Assessment_Workflow_for_Conceptual_Pilot_Plant_Design.pdf",
            ),
        ],
    },
    {
        "id": "tokamak",
        "group_label": "Stability & Disruption",
        "title": "Tokamak Stability & Disruption",
        "summary": "Study the instabilities that limit tokamak operation and the physics that can inform disruption mitigation.",
        "overview": (
            "We examine ideal MHD, tearing modes, and kinetic stabilization in plasmas with positive and "
            "negative triangularity. We also model runaway electrons, vertical displacement events, "
            "and their interaction with 3D resonant magnetic fields."
        ),
        "topics": ["MHD stability", "Runaway electrons", "Vertical displacement", "Disruption mitigation"],
        "description": (
            "Tokamak operation is limited by instabilities that can degrade confinement or abruptly terminate a "
            "discharge. We study how tokamak shape and plasma conditions set those limits, then model how the "
            "plasma and its current evolve during a disruption."
        ),
        "focus": [
            (
                "Stability and plasma shaping",
                "We analyze ideal MHD modes and resistive tearing modes to assess the stability margins of candidate "
                "operating conditions. We compare positive- and negative-triangularity plasmas to study how cross-sectional "
                "shape changes those margins and how particle dynamics may stabilize specific modes.",
            ),
            (
                "Resonant layers in rotating plasmas",
                "A thin plasma layer at a resonant magnetic surface helps determine the response to a 3D perturbation. "
                "We develop drift-MHD models of these layers and compare analytical predictions with calculations, "
                "including in the electron-viscosity regime of slowly rotating plasmas.",
            ),
            (
                "Runaway electrons and vertical motion",
                "The rapid decay of plasma current during a disruption can induce an electric field that accelerates "
                "runaway electrons. We use reduced models, including a three-wire model, to study the interplay between "
                "runaway current and vertical displacement. We also model the electron cyclotron emission produced "
                "by runaway electrons during the plateau phase.",
            ),
        ],
        "reading": [
            ("Resonant layers in the electron-viscosity regime", "https://doi.org/10.1063/5.0288488"),
            ("Non-thermal emission during a runaway plateau", "https://doi.org/10.1063/5.0341622"),
        ],
    },
]

PROFESSOR = {
    "name": "Jong-Kyu Park",
    "photo": "jong-kyu_park.webp",
    "affiliation": "Department of Nuclear Engineering, Seoul National University",
    "bio": [
        (
            "Jong-Kyu Park is a professor of nuclear engineering at Seoul National University. "
            "He studies how three-dimensional magnetic fields affect the equilibrium, stability, and transport "
            "of magnetically confined plasmas. His research combines plasma response theory, computational "
            "modeling, and experiments to use 3D fields to control instabilities and improve confinement "
            "in tokamaks and to guide the design of stellarators."
        ),
        (
            "His work on resonant magnetic perturbations in KSTAR investigates how carefully shaped fields "
            "can suppress edge instabilities. In parallel, he studies neoclassical transport and magnetic "
            "field optimization to understand how departures from axisymmetry affect plasma behavior."
        ),
        (
            "After completing his doctorate at Princeton University in 2009, Park joined Princeton Plasma "
            "Physics Laboratory (PPPL) as a staff physicist and became a principal research physicist in "
            "2016. He led work on non-axisymmetric control coils for NSTX-U and international projects "
            "on long-pulse tokamak operation supported by the U.S. Department of Energy. His collaborations "
            "have included work on error-field correction for ITER and KSTAR. He was named an ITER Science "
            "Fellow in 2020 and joined Seoul National University in 2023."
        ),
    ],
    "appointments": [
        ("Professor, Department of Nuclear Engineering", "Seoul National University", "2023–present"),
        ("ITER Science Fellow", "ITER Organization", "appointed 2020"),
        ("Principal Research Physicist", "Princeton Plasma Physics Laboratory", "2016–2023"),
        ("Faculty Lecturer, Plasma Physics Program", "Princeton University", "appointed 2013"),
        ("Visiting Professor", "National Institute for Fusion Science, Japan", "2013"),
        ("Research Physicist", "Princeton Plasma Physics Laboratory", "2012–2016"),
        ("Staff Physicist", "Princeton Plasma Physics Laboratory", "2009–2012"),
    ],
    "education": [
        ("Ph.D. in Astrophysical Sciences", "Princeton University", "2009"),
        ("M.S. in Nuclear Engineering", "Seoul National University", "2002"),
        ("B.S. in Nuclear Engineering", "Seoul National University", "2000"),
    ],
    "email": "jkpark@snu.ac.kr",
    "awards": [
        {
            "title": "Kaul Foundation Prize for Excellence in Plasma Physics Research and Technology Development",
            "year": "2021",
            "organization": "Princeton University",
            "description": (
                "Recognized for research on how optimized three-dimensional magnetic fields "
                "can suppress edge-localized modes in tokamaks."
            ),
        },
        {
            "title": "Outstanding Reviewer Award",
            "year": "2021",
            "organization": "Plasma Physics and Controlled Fusion, IOP Publishing",
        },
        {
            "title": "Outstanding Young Researcher Award",
            "year": "2011",
            "organization": "Association of Korean Physicists in America",
        },
        {
            "title": "Early Career Award in Fusion Energy Science",
            "year": "2010",
            "organization": "U.S. Department of Energy",
        },
        {
            "title": "Marshall N. Rosenbluth Outstanding Doctoral Thesis Award",
            "year": "2010",
            "organization": "American Physical Society",
        },
        {
            "title": "Excellent Graduate Student Presentation",
            "year": "2008",
            "organization": "International Sherwood Fusion Theory Conference",
        },
    ],
    "selected_publications": [
        {
            "title": "Optimizing 3D magnetic perturbations for edge instability control in the KSTAR tokamak",
            "authors": "Jong-Kyu Park",
            "citation": "Reviews of Modern Plasma Physics 8, 1 (2024) · Published online December 2023",
            "source": "https://doi.org/10.1007/s41614-023-00137-0",
        },
        {
            "title": "Parametric dependencies of resonant layer responses across linear, two-fluid, drift-MHD regimes",
            "authors": "Jong-Kyu Park",
            "citation": "Physics of Plasmas 29, 072506 (2022)",
            "source": "https://doi.org/10.1063/5.0093079",
        },
        {
            "title": "Quasisymmetric Optimization of Nonaxisymmetry in Tokamaks",
            "authors": (
                "J.-K. Park, S. M. Yang, N. C. Logan, Q. Hu, C. Zhu, M. C. Zarnstorff, "
                "R. Nazikian, C. Paz-Soldan, Y. M. Jeon, and W. H. Ko"
            ),
            "citation": "Physical Review Letters 126, 125001 (2021)",
            "source": "https://doi.org/10.1103/PhysRevLett.126.125001",
        },
        {
            "title": "3D field phase-space control in tokamak plasmas",
            "authors": (
                "Jong-Kyu Park, YoungMu Jeon, Yongkyoon In, Joon-Wook Ahn, Raffi Nazikian, "
                "Gunyoung Park, Jaehyun Kim, HyungHo Lee, WonHa Ko, Hyun-Seok Kim, Nikolas C. Logan, "
                "Zhirui Wang, Eliot A. Feibush, Jonathan E. Menard, and Michael C. Zarnstroff"
            ),
            "citation": "Nature Physics 14, 1223–1228 (2018)",
            "source": "https://doi.org/10.1038/s41567-018-0268-8",
        },
    ],
}

# Group labels follow the public lab roster. A member or alumnus may add a photo filename.
PEOPLE_GROUPS = [
    {
        "title": "Postdoctoral researchers",
        "people": [
            {
                "name": "Dr. Yeongsun Lee",
                "slug": "yeongsun-lee",
                "orcid": "https://orcid.org/0000-0003-4474-416X",
                "interest": "Runaway electrons and resonant layer response",
                "email": "leeys1996@snu.ac.kr",
                "photo": "yeongsun_lee.webp",
                "education": [
                    ("Ph.D. in Nuclear Engineering", "Seoul National University", "2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2020"),
                ],
            },
        ],
    },
    {
        "title": "Ph.D. program",
        "people": [
            {
                "name": "Hong-Sik Yun",
                "slug": "hong-sik-yun",
                "orcid": "https://orcid.org/0009-0004-4693-1932",
                "interest": "3D MHD, IMAS, and spherical tokamaks",
                "research_group": "reactor-design",
                "email": "peppertonic18@snu.ac.kr",
                "photo": "hongsik_yun.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2023"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2023"),
                ],
            },
            {
                "name": "Seahyun Jo",
                "slug": "seahyun-jo",
                "orcid": "https://orcid.org/0009-0003-7673-107X",
                "interest": "MHD and computational physics",
                "research_group": "3d-physics",
                "email": "goraering@snu.ac.kr",
                "photo": "seahyun_jo.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2025"),
                ],
            },
            {
                "name": "Sungjun Han",
                "slug": "sungjun-han",
                "orcid": "https://orcid.org/0009-0005-2315-1324",
                "interest": "Transport in KSTAR with 3D field perturbations",
                "research_group": "3d-physics",
                "email": "terahan00@snu.ac.kr",
                "photo": "sungjun_han.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2025"),
                ],
            },
            {
                "name": "Jaebeom Cho",
                "slug": "jaebeom-cho",
                "interest": "Tokamak equilibrium and reactor design",
                "research_group": "reactor-design",
                "email": "aspire1019@snu.ac.kr",
                "photo": "jaebeom_cho.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2025"),
                ],
            },
            {
                "name": "Junyoung Jang",
                "slug": "junyoung-jang",
                "orcid": "https://orcid.org/0009-0009-1884-7625",
                "interest": "3D plasma instabilities",
                "research_group": "stellarator",
                "email": "jy021125@snu.ac.kr",
                "photo": "junyoung_jang.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2025"),
                ],
            },
            {
                "name": "Seungho Lee",
                "slug": "seungho-lee",
                "orcid": "https://orcid.org/0009-0000-8019-5669",
                "interest": "Stellarator neoclassical transport",
                "research_group": "stellarator",
                "email": "dltmdgh0423@snu.ac.kr",
                "photo": "seungho_lee.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Mechanical Engineering", "Seoul National University", "2025"),
                ],
            },
            {
                "name": "Jaemyoung Lee",
                "slug": "jaemyoung-lee",
                "interest": "Resistive instabilities",
                "research_group": "tokamak",
                "email": "jmlmir@snu.ac.kr",
                "photo": "jaymyoung_lee.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2025"),
                ],
            },
        ],
    },
    {
        "title": "M.S. program",
        "people": [
            {
                "name": "Gwang-Geun Seo",
                "slug": "gwang-geun-seo",
                "orcid": "https://orcid.org/0009-0006-9942-1201",
                "scholar": "https://scholar.google.com/citations?user=KTO61GYAAAAJ",
                "interest": "3D MHD, error field correction, and commercial fusion",
                "research_group": "3d-physics",
                "email": "tjrhkdrms@snu.ac.kr",
                "photo": "gwanggeun_seo.webp",
                "education": [
                    ("M.S. program in Nuclear Engineering", "Seoul National University", "Since 2025"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2025"),
                ],
            },
            {
                "name": "Hyun-Su Kim",
                "slug": "hyun-su-kim",
                "interest": "Vertical displacement and runaway current during disruptions",
                "research_group": "tokamak",
                "email": "kimhs1197@snu.ac.kr",
                "photo": "hyunsu_kim.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2026"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2026"),
                ],
            },
            {
                "name": "Jungbien Moon",
                "slug": "jungbien-moon",
                "interest": "Plasma guiding-center simulation",
                "research_group": "stellarator",
                "email": "rjrj524@snu.ac.kr",
                "photo": "jungbien_moon.webp",
                "education": [
                    ("M.S. program in Nuclear Engineering", "Seoul National University", "Since 2026"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2026"),
                ],
            },
            {
                "name": "Tchanou Park",
                "slug": "tchanou-park",
                "orcid": "https://orcid.org/0009-0008-1471-2013",
                "interest": "3D beam tracing and wave–particle interactions",
                "research_group": "stellarator",
                "email": "ignatius@snu.ac.kr",
                "photo": "tchanou_park.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2026"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2026"),
                ],
            },
            {
                "name": "Jonghyeon Ko",
                "slug": "jonghyeon-ko",
                "orcid": "https://orcid.org/0009-0003-0643-0116",
                "interest": "Flexible stellarator configurations and coil design",
                "research_group": "stellarator",
                "email": "rhwhdgus@snu.ac.kr",
                "photo": "jonghyeon_ko_new.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program in Nuclear Engineering", "Seoul National University", "Since 2026"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "2026"),
                ],
            },
        ],
    },
    {
        "title": "Undergraduate researchers",
        "people": [
            {
                "name": "Gwangmin Koh",
                "slug": "gwangmin-koh",
                "interest": "Stellarator–tokamak hybrids and coil optimization",
                "research_group": "tokamak",
                "email": "kmkm2201@snu.ac.kr",
                "photo": "gwangmin_koh.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program", "", "Expected start in 2027"),
                    ("B.S. in Nuclear Engineering", "Seoul National University", "Expected graduation in 2027"),
                ],
            },
            {
                "name": "Jaehyun Kwak",
                "slug": "jaehyun-kwak",
                "interest": "Tearing mode instabilities",
                "email": "jhkwag@snu.ac.kr",
                "photo": "jaehyun_kwag.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program", "", "Expected start in 2027"),
                    ("B.S. in Physics", "Seoul National University", "Expected graduation in 2027"),
                ],
            },
            {
                "name": "Dokyung Kim",
                "slug": "dokyung-kim",
                "interest": "MHD and computational physics",
                "photo": "dokyung_kim.webp",
                "education": [
                    ("Integrated M.S.–Ph.D. program", "", "Expected start in 2027"),
                    ("B.S. in Physics", "Ulsan National Institute of Science and Technology", "Expected graduation in 2027"),
                ],
            },
            {
                "name": "Yeram Kwon",
                "slug": "yeram-kwon",
                "interest": "Computational plasma physics and stellarator optimization",
                "research_group": "stellarator",
                "email": "yeramkwon@snu.ac.kr",
                "photo": "yeram_kwon.webp",
                "education": [("B.S. program in Nuclear Engineering", "Seoul National University", "Since 2024")],
            },
            {
                "name": "Sangwon Kim",
                "slug": "sangwon-kim",
                "interest": "RMP Coil Optimization for ELM Suppression",
                "research_group": "3d-physics",
                "email": "karimm1122@snu.ac.kr",
                "photo": "sangwon_kim.webp",
                "education": [("B.S. program in Nuclear Engineering", "Seoul National University", "Since 2024")],
            },
            {
                "name": "Jonghyuk Lee",
                "slug": "jonghyuk-lee",
                "interest": "Stellarator divertor optimization and edge physics",
                "research_group": "stellarator",
                "email": "qpprsun1234@snu.ac.kr",
                "photo": "jonghyuk_lee.webp",
                "education": [("B.S. program in Nuclear Engineering", "Seoul National University", "Since 2024")],
            },
        ],
    },
]

ALUMNI_GROUPS = [
    {
        "title": "M.S.",
        "people": [
            {
                "name": "Taegeun Jeong",
                "slug": "taegeun-jeong",
                "orcid": "https://orcid.org/0009-0003-8042-6940",
                "roster_degree": "M.S. in Nuclear Engineering, 2026, SNU",
                "roster_position": "Currently in the Ph.D. program at UW–Madison",
                "photo": "taegeun_jeong.webp",
                "current_affiliation": (
                    "Currently a Ph.D. student at the University of Wisconsin–Madison, "
                    "Department of Nuclear Engineering and Engineering Physics"
                ),
                "thesis": "Design study of a flexible stellarator with multiple optimized equilibria",
            },
        ],
    },
    {
        "title": "Undergrad",
        "people": [
            {
                "name": "Sunjae Lee",
                "slug": "sunjae-lee",
                "orcid": "https://orcid.org/0009-0002-4015-578X",
                "roster_degree": "B.S. in Physics and Computer Science, 2026, SNU",
                "roster_position": "Currently in the Ph.D. program at Columbia (APAM)",
                "profile_degree": "B.S. in Physics and Computer Science, 2026, SNU (College of Liberal Studies)",
                "current_affiliation": (
                    "Currently a Ph.D. student at Columbia University, "
                    "Department of Applied Physics and Applied Mathematics (APAM)"
                ),
            },
            {
                "name": "Junsang Hwang",
                "slug": "junsang-hwang",
                "orcid": "https://orcid.org/0009-0002-5249-5407",
                "roster_degree": "B.S. in Physics, 2025, SNU",
                "roster_position": "Currently in the Ph.D. program at Princeton (PPPL)",
                "current_affiliation": (
                    "Currently a Ph.D. student in the Program in Plasma Physics at Princeton University, "
                    "based at Princeton Plasma Physics Laboratory (PPPL)"
                ),
            },
        ],
    },
]

NEWS = [
    {
        "date": "2026-10-16",
        "title": "Hong-Sik, Jaemyoung, and Gwang-Geun received Poster Prizes at AAPPS-DPP 2026",
        "summary": "The prizes were presented on the final day of the conference in Busan, South Korea.",
        "gallery": {
            "caption": "Poster Prize ceremony at AAPPS-DPP 2026 in Busan.",
            "photos": [
                ("aapps-dpp-2026-award-group.webp", "Poster Prize recipients holding certificates on stage", 1920, 1440),
                ("aapps-dpp-2026-award-stage.webp", "A wider view of the Poster Prize recipients on stage", 1920, 1440),
                ("aapps-dpp-2026-award-ceremony.webp", "The conference screen listing the Poster Prize recipients", 1920, 1440),
            ],
        },
    },
    {
        "date": "2026-09-29",
        "title": "Yeongsun received the inaugural Sang Hee Hong Early-Career Research Award in Plasma and Fusion",
        "summary": (
            "The award (홍상희 플라즈마핵융합 신진학술상) honors Professor Sang Hee Hong of Seoul National "
            "University’s Department of Nuclear Engineering and supports the development of plasma science in Korea. "
            "It recognizes doctoral graduates of the university’s Energy Systems Engineering program for outstanding "
            "dissertations in plasma and fusion research. At the award symposium, Yeongsun presented research on "
            "runaway electrons during tokamak startup."
        ),
        "gallery": {
            "caption": "Research presentation and award ceremony at the inaugural symposium.",
            "photos": [
                ("early-career-2026-presentation.webp", "Presentation on runaway electrons during tokamak startup", 1920, 1440),
                ("early-career-2026-award.webp", "Award recipient and presenter holding the award certificate", 1440, 1920),
            ],
        },
    },
    {
        "date": "2026-09-15",
        "title": "The lab held a dinner to mark the start of the fall semester",
        "gallery": {
            "caption": "The lab gathered for dinner at the start of the fall semester.",
            "photos": [
                ("fall-2026-lab-dinner.webp", "Lab members gathered around the table at the fall semester dinner", 1440, 1920),
            ],
        },
    },
    {
        "date": "2026-07-16",
        "title": "The lab celebrated Taegeun and Sunjae’s graduations",
        "summary": (
            "Congratulations to Taegeun Jeong and Sunjae Lee! Thank you both for all you brought to 3DST. "
            "We’ll be cheering you on wherever your research takes you next."
        ),
        "gallery": {
            "caption": "Graduation photos with the lab on July 16, 2026.",
            "photos": [
                ("graduation-2026-lab.webp", "Lab members celebrate a graduate in a cap and gown in the lab", 1600, 1200),
                ("graduation-2026-group.webp", "Graduation group photo in front of the lab’s research posters", 1600, 1200),
            ],
        },
    },
    {
        "date": "2026-07-07",
        "title": "3DST held its first lab workshop on Daebudo",
        "summary": "The lab gathered on Daebudo, South Korea, for a two-day workshop on July 7–8, 2026.",
        "gallery": {
            "caption": "Jonghyeon Ko landed the workshop’s catch of the day.",
            "photos": [
                ("daebudo-workshop-2026-group.webp", "The 3DST group at its first lab workshop on Daebudo", 1920, 1080),
                ("daebudo-workshop-2026-catch.webp", "Jonghyeon Ko holds up the fish he caught during the workshop", 1028, 1440),
            ],
        },
    },
    {
        "date": "2026-06-29",
        "title": "The lab shared a video on stellarator design",
        "summary": (
            "Taegeun discussed designing quasi-symmetric stellarators for future fusion reactors in a video "
            "from Seoul National University’s Department of Nuclear Engineering."
        ),
        "link": ("Watch on YouTube", "https://www.youtube.com/watch?v=IBzHObHbqO0"),
    },
    {
        "date": "2025-12-20",
        "title": "The lab gathered for its year-end dinner",
        "gallery": {
            "caption": "3DST members at the December 2025 lab dinner.",
            "photos": [
                ("year-end-2025-lab-dinner.webp", "Lab members posing for a group photo around the dinner table", 1920, 1440),
            ],
        },
    },
    {
        "date": "2025-09-26",
        "title": "Seungho won a Best Poster Award at AAPPS-DPP",
        "summary": "The award was presented at the AAPPS-DPP conference in Fukuoka, Japan.",
        "gallery": {
            "caption": "Best Poster Award ceremony at AAPPS-DPP in Fukuoka.",
            "photos": [
                ("aapps-dpp-2025-poster-award.webp", "Poster award recipients holding certificates on stage", 1920, 865),
            ],
        },
    },
    {
        "date": "2025-09-22",
        "title": "Yeongsun received the Kunioki Mima U30 Award",
        "summary": "AAPPS-DPP recognized Yeongsun in the magnetic fusion category in Fukuoka, Japan.",
        "gallery": {
            "caption": "Kunioki Mima U30 Award ceremony at AAPPS-DPP in Fukuoka.",
            "photos": [
                ("aapps-dpp-2025-mima-u30-award.webp", "The Kunioki Mima U30 Award being presented on stage", 1440, 1920),
            ],
        },
    },
    {
        "date": "2025-07-04",
        "title": "Hong-Sik won Best Poster Award at the ITER School",
        "summary": "The poster was recognized at the 2025 ITER School.",
        "gallery": {
            "caption": "Best Poster Award ceremony at the 14th ITER International School.",
            "photos": [
                ("iter-school-2025-poster-award.webp", "A speaker with a microphone at the ITER International School ceremony", 1920, 1081),
            ],
        },
    },
    {
        "date": "2025-06-13",
        "title": "Seungho won a Best Poster Award at IFPC",
        "summary": "The fourth International Fusion and Plasma Conference was held in Daejeon, South Korea.",
        "gallery": {
            "caption": "Best Poster Awards at the fourth IFPC in Daejeon.",
            "photos": [
                ("ifpc-2025-poster-award.webp", "The Best Poster Award presented on stage with Seungho’s poster title projected behind it", 1920, 1440),
            ],
        },
    },
    {
        "date": "2025-06-10",
        "title": "Jong-Kyu Park received an Award of Appreciation at IFPC",
        "summary": "Professor Park was recognized at the fourth IFPC in Daejeon, South Korea.",
        "gallery": {
            "caption": "Award of Appreciation at the Korea Fusion Energy Development Forum in Daejeon.",
            "photos": [
                ("fusion-forum-2025-award-presentation.webp", "The forum screen recognizes Professor Park’s contributions to plasma control at KSTAR", 1400, 1050),
                ("fusion-forum-2025-award-stage.webp", "The award recipient on stage at the Korea Fusion Energy Development Forum", 1050, 1400),
                ("fusion-forum-2025-award-screen.webp", "A wide view of the forum stage and Professor Park’s award citation", 1440, 1081),
            ],
        },
    },
    {
        "date": "2025-05-15",
        "title": "The lab celebrated Teachers’ Day",
        "gallery": {
            "caption": "Teachers’ Day with the 3DST lab.",
            "photos": [
                ("teachers-day-2025-celebration.webp", "Lab members presenting flowers and a cake for Teachers’ Day", 1920, 1440),
                ("teachers-day-2025-lab-group.webp", "The lab posing for a Teachers’ Day group photo on the campus steps", 1920, 1440),
            ],
        },
    },
    {
        "date": "2024-06-28",
        "title": "Taegeun won a Best Student Poster Award at IFPC",
        "summary": "The award was presented at the third International Fusion and Plasma Conference in Seoul, South Korea.",
    },
]

PRESENTATION_CONFERENCES = {
    "aps-dpp-2026": {
        "name": "68th Annual Meeting of the American Physical Society Division of Plasma Physics",
        "location": "Chicago, USA",
        "start_date": "2026-11-02",
        "end_date": "2026-11-06",
    },
    "rem-2026": {
        "name": "Joint 13th Runaway Electron Modelling and EUROfusion WPTE RT03 Analysis Meeting",
        "location": "Stockholm, Sweden",
        "start_date": "2026-06-15",
        "end_date": "2026-06-18",
    },
    "aapps-dpp-2026": {
        "name": "10th Asia-Pacific Conference on Plasma Physics",
        "location": "Busan, South Korea",
        "start_date": "2026-10-11",
        "end_date": "2026-10-16",
    },
    "h-mode-2026": {
        "name": "20th International Workshop on H-mode Physics and Transport Barriers",
        "location": "Seoul, South Korea",
        "start_date": "2026-09-08",
        "end_date": "2026-09-11",
    },
    "eps-plasma-2026": {
        "name": "52nd European Physical Society Conference on Plasma Physics",
        "location": "Edinburgh, United Kingdom",
        "start_date": "2026-06-29",
        "end_date": "2026-07-03",
    },
    "stochasticity-workshop-2026": {
        "name": "12th International Workshop on Stochasticity in Fusion Plasmas",
        "location": "Higashi-Hiroshima, Japan",
        "start_date": "2026-06-02",
        "end_date": "2026-06-04",
    },
    "kps-spring-2026": {
        "name": "Korean Physical Society Spring Meeting",
        "location": "Daejeon, South Korea",
        "start_date": "2026-04-21",
        "end_date": "2026-04-24",
    },
    "ishw-2026": {
        "name": "25th International Stellarator–Heliotron Workshop",
        "location": "Córdoba, Spain",
        "start_date": "2026-04-20",
        "end_date": "2026-04-24",
    },
    "aps-dpp-2025": {
        "name": "67th Annual Meeting of the American Physical Society Division of Plasma Physics",
        "location": "Long Beach, USA",
        "start_date": "2025-11-17",
        "end_date": "2025-11-21",
    },
    "iaea-fec-2025": {
        "name": "30th International Atomic Energy Agency Fusion Energy Conference",
        "location": "Chengdu, China",
        "start_date": "2025-10-13",
        "end_date": "2025-10-18",
    },
    "aapps-dpp-2025": {
        "name": "9th Asia-Pacific Conference on Plasma Physics",
        "location": "Fukuoka, Japan",
        "start_date": "2025-09-21",
        "end_date": "2025-09-26",
    },
    "mhd-stability-2025": {
        "name": "29th Workshop on MHD Stability Control",
        "location": "Princeton, USA",
        "start_date": "2025-07-23",
        "end_date": "2025-07-25",
    },
    "disruptions-workshop-2025": {
        "name": "Theory and Simulation of Disruptions Workshop",
        "location": "Princeton, USA",
        "start_date": "2025-07-21",
        "end_date": "2025-07-23",
    },
    "eps-plasma-2025": {
        "name": "51st European Physical Society Conference on Plasma Physics",
        "location": "Vilnius, Lithuania",
        "start_date": "2025-07-07",
        "end_date": "2025-07-11",
    },
    "iter-school-2025": {
        "name": "14th ITER International School",
        "location": "Aix-en-Provence, France",
        "start_date": "2025-06-30",
        "end_date": "2025-07-04",
    },
    "kfe-uk-workshop-2025": {
        "name": "2nd Korea Institute of Fusion Energy–United Kingdom Fusion Centres for Doctoral Training Workshop",
        "location": "Daejeon, South Korea",
        "start_date": "2025-06-24",
        "end_date": "2025-06-27",
    },
    "ifpc-2025": {
        "name": "4th International Fusion and Plasma Conference",
        "location": "Daejeon, South Korea",
        "start_date": "2025-06-09",
        "end_date": "2025-06-13",
    },
    "kps-spring-2025": {
        "name": "Korean Physical Society Spring Meeting",
        "location": "Daejeon, South Korea",
        "start_date": "2025-04-23",
        "end_date": "2025-04-25",
    },
    "ishw-2024": {
        "name": "24th International Stellarator Heliotron Workshop",
        "location": "Hiroshima, Japan",
        "start_date": "2024-09-09",
        "end_date": "2024-09-13",
    },
    "ifpc-2024": {
        "name": "3rd International Fusion and Plasma Conference",
        "location": "Seoul, South Korea",
        "start_date": "2024-06-24",
        "end_date": "2024-06-28",
    },
}

PRESENTATIONS = [
    {
        "conference": "aps-dpp-2026",
        "title": "Quantum-Mechanical Description of Inelastic Energy Straggling for Primary Runaway-Electron Generation in Partially-Ionized Plasmas",
        "authors": ["Yeongsun Lee", "Pavel Aleynikov", "Jong-Kyu Park"],
        "formats": ["Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Quantum Kinetics of Fast-Electron Inelastic Collisions in Partially-Ionized Plasmas",
        "authors": ["Yeongsun Lee", "Pavel Aleynikov", "Jong-Kyu Park"],
        "formats": ["Oral", "Invited"],
    },
    {
        "conference": "rem-2026",
        "title": "Quantum Kinetics of Fast-Electron Inelastic Collisions in Partially-Ionized Plasmas",
        "authors": ["Yeongsun Lee", "Pavel Aleynikov", "Jong-Kyu Park"],
        "formats": ["Oral", "Remote"],
    },
    {
        "conference": "iaea-fec-2025",
        "title": "Modelling of mildly relativistic runaway electrons: Development of reduced-kinetic model and validation in KSTAR ohmic startup",
        "authors": [
            "Yeongsun Lee", "Peter C. de Vries", "Pavel Aleynikov", "Hyun-Tae Kim", "Jeongwon Lee",
            "Jinwoo Gwak", "Kikyung Park", "Geunho Nam", "Jong-Kyu Park", "Yong-Su Na",
        ],
        "formats": ["Oral", "Poster"],
    },
    {
        "conference": "aapps-dpp-2025",
        "title": "Binary Nature of Collisions Facilitates Runaway Electron Generation in Weakly Ionized Plasmas",
        "authors": [
            "Yeongsun Lee", "Pavel Aleynikov", "Peter C. de Vries", "Hyun-Tae Kim", "Jeongwon Lee",
            "Mathias Hoppe", "Jong-Kyu Park", "Gyungjin Choi", "Jinwoo Gwak", "Yong-Su Na",
        ],
        "formats": ["Oral"],
    },
    {
        "conference": "eps-plasma-2025",
        "title": "Resonant Layer Responses to Non-Axisymmetric Magnetic Perturbations in Two-Fluid, Drift-MHD Regimes",
        "authors": ["Yeongsun Lee", "Jong-Kyu Park", "Jace Waybright", "Yong-Su Na"],
        "formats": ["Oral"],
    },
    {
        "conference": "aps-dpp-2026",
        "title": "Global Orbit and Electric Field Effects Across Collisional Regimes in Stellarator Neoclassical Transport",
        "authors": ["Seungho Lee", "Shinsuke Satake", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "aps-dpp-2026",
        "title": "Revised Intrinsic Error Field Assessment in KSTAR from Local Penetration Diagnostics",
        "authors": [
            "Gwang-Geun Seo",
            "J. Kim",
            "Yeongsun Lee",
            "Sungjun Han",
            "J. W. Juhn",
            "S. M. Yang",
            "H. Han",
            "Y. M. Jeon",
            "G. Y. Park",
            "H.-S. Kim",
            "E. M. Bursch",
            "N. C. Logan",
            "Jong-Kyu Park",
        ],
        "formats": ["Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Generalization of Greene’s Local Ballooning Perturbation Theory to Arbitrary Straight-Field-Line Coordinates",
        "authors": ["Jaemyoung Lee", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": (
            "Integrated Data Platform for the University-Scale Tokamak VEST: Coupling Experiments, "
            "Modeling, and Data Science with IMAS ontology"
        ),
        "authors": [
            "Hong-Sik Yun",
            "Sunjae Lee",
            "Laurent Terzolo",
            "Gun-woo Nam",
            "Jongmin Lee",
            "Dae-Won Ok",
            "Eunwoo Lee",
            "Y. S. Hwang",
            "VEST Team",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster", "Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Intrinsic Error Field Diagnosis in KSTAR via Cross-Geometry Compass Scans and Rotating-RMP Validation",
        "authors": [
            "Gwang-Geun Seo",
            "Yeongsun Lee",
            "Sungjun Han",
            "Jayhyun Kim",
            "June-Woo Juhn",
            "Seong-Moo Yang",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster", "Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Optimizing K-DEMO Scenarios with MHD Stability Assessment and 3D Field Control",
        "authors": [
            "Jaebeom Cho",
            "Jaemyoung Lee",
            "Seahyun Jo",
            "Sungjun Han",
            "Hyun-Su Kim",
            "Jaemin Kwon",
            "Bonggeun Hong",
            "Christopher Hansen",
            "Jong-Kyu Park",
        ],
        "formats": ["Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Optimization of Core Configurations and Edge Magnetic Topology in a Flexible Stellarator",
        "authors": ["Jonghyeon Ko", "Junyoung Jang", "Seungho Lee", "Jaebeom Cho", "Seahyun Jo", "Jong-Kyu Park"],
        "formats": ["Poster", "Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Sensitivity of quasisymmetry on nonambipolar transport in flexible stellarators",
        "authors": ["Jong-Kyu Park"],
        "author_note": (
            "on behalf of the Korean flexible stellarator project team and collaborators at Princeton University "
            "and the National Institute for Fusion Science in Japan"
        ),
        "formats": ["Oral"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Perturbed Equilibrium Approach for Stability in Stellarators",
        "authors": ["Junyoung Jang", "Jacob Halpern", "Jaemyoung Lee", "Nikolas C. Logan", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Velocity-Space Dependence of Guiding Center Drift Geometry in Three-Dimensional Magnetic Fields",
        "authors": ["Jungbien Moon", "Taegeun Jeong", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Robustness and Effects of Quasi-Symmetric Magnetic Perturbation in KSTAR",
        "authors": [
            "Sungjun Han",
            "Gwang-Geun Seo",
            "Yeongsun Lee",
            "Seahyun Jo",
            "Min-woo Kim",
            "Gun-Yeong Park",
            "Seong-Moo Yang",
            "Jeongwon Lee",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Runaway Electron Mitigation Scenario Development in Compact Pilot Device",
        "authors": ["Hyun-Su Kim", "Yeongsun Lee", "Gwangmin Koh", "Chanyoung Lee", "Jayhyun Kim", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "aapps-dpp-2026",
        "title": "Development of a 3D Beam Tracing Code for Broad Physics Applications",
        "authors": ["Tchanou Park", "Yeongsun Lee", "Jaebeom Cho", "Sungjun Han", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "h-mode-2026",
        "title": "Extended Resonant Layer Responses to Non-Axisymmetric Magnetic Perturbations in Two-Fluid, Drift-MHD Regimes",
        "authors": ["Yeongsun Lee", "Jace Waybright", "Yong-Su Na", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "h-mode-2026",
        "title": (
            "Understanding 3D plasma response for ELM and error field control in "
            "MAST-U Spherical Tokamak using a perturbed equilibrium approach"
        ),
        "authors": ["Hong-Sik Yun", "David A. Ryan", "Yeongsun Lee", "Lucy Kogan", "Cameron Olde", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "h-mode-2026",
        "title": "Extended validation of Quasi-Symmetric Magnetic Perturbations in KSTAR H-mode",
        "authors": [
            "Sungjun Han",
            "Gwang-Geun Seo",
            "Yeongsun Lee",
            "Seahyun Jo",
            "Min-woo Kim",
            "Gun-Yeong Park",
            "Seong-Moo Yang",
            "Jeongwon Lee",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "eps-plasma-2026",
        "title": "Torque-aware error field correction for ITER using quasi-symmetric magnetic perturbations",
        "authors": ["Gwang-Geun Seo", "Sungjun Han", "M. Dubrov", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "eps-plasma-2026",
        "title": (
            "Understanding 3D plasma response for ELM and error field control in "
            "MAST-U Spherical Tokamak using a perturbed equilibrium approach"
        ),
        "authors": ["Hong-Sik Yun", "David A. Ryan", "Yeongsun Lee", "Lucy Kogan", "Cameron Olde", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "stochasticity-workshop-2026",
        "title": "Analysis of K-DEMO MHD Instabilities and 3D Coil Design",
        "authors": [
            "Jaebeom Cho",
            "Jaemyoung Lee",
            "Seahyun Jo",
            "Sungjun Han",
            "Jaemin Kwon",
            "Bonggeun Hong",
            "Christopher Hansen",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "stochasticity-workshop-2026",
        "title": "Extended MHD Analysis of 3-D Field Optimization",
        "authors": ["Seahyun Jo", "Sungjun Han", "Andreas Kleiner", "Taegeun Jeong", "Jaebeom Cho", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "ishw-2026",
        "title": "Design study of a flexible stellarator with multiple optimized equilibria",
        "authors": [
            "Taegeun Jeong",
            "Jonghyeon Ko",
            "Junyoung Jang",
            "Seungho Lee",
            "Seahyun Jo",
            "Hengqian Liu",
            "Guodong Yu",
            "Caoxiang Zhu",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "ishw-2026",
        "title": "Virtual Coil Winding Surface Reconstruction from Modular Coils",
        "authors": ["Jonghyeon Ko", "Taegeun Jeong", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "ishw-2026",
        "title": "Effect of Radial Electric Field on Neoclassical Transport and Viscosity Mode Spectra in Stellarators",
        "authors": ["Seungho Lee", "Shinsuke Satake", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "ishw-2026",
        "title": "Perturbed Equilibrium Approach for Stability in Stellarators",
        "authors": ["Junyoung Jang", "Jaemyoung Lee", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2026",
        "title": (
            "Radial Modification of Drift Surfaces of Passing Particles in Three-Dimensional Magnetic Fields "
            "and Its Application to Coil–Plasma Geometry Analysis"
        ),
        "authors": ["Jungbien Moon", "Taegeun Jeong", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2026",
        "title": "Virial Analysis and Global Energy Confinement Scaling in the VEST Spherical Tokamak",
        "authors": [
            "Hong-Sik Yun",
            "Sunjae Lee",
            "Laurent Terzolo",
            "Gunwoo Nam",
            "Jongmin Lee",
            "Y. S. Hwang",
            "VEST Team",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2026",
        "title": "MHD Stability and Disruption Analysis for Korean Compact Pilot Device",
        "authors": ["Jong-Kyu Park", "Yeongsun Lee", "Jaebeom Cho", "Jaemyoung Lee", "Seahyun Jo", "Hyun-Su Kim"],
        "formats": ["Oral"],
    },
    {
        "conference": "aps-dpp-2025",
        "title": "Quasi-symmetric magnetic perturbation for robust tokamak operation",
        "authors": ["Sungjun Han", "Gwang-Geun Seo", "Jisung Kang", "Seahyun Jo", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "aps-dpp-2025",
        "title": "Sensitivity of quasisymmetry in flexible stellarator optimization",
        "authors": [
            "Jong-Kyu Park",
            "Taegeun Jeong",
            "Junyoung Jang",
            "Seungho Lee",
            "Jonghyeon Ko",
            "Seahyun Jo",
            "D. Panici",
            "R. Gaur",
            "H. Liu",
            "C. Zhu",
            "S. Satake",
            "N. Ferraro",
            "E. Kolemen",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "aps-dpp-2025",
        "title": "Kinetic MHD Stability of Low-n Modes in Negative Triangularity Plasmas",
        "authors": ["Sunjae Lee", "Jaebeom Cho", "Oak Nelson", "Carlos Paz-Soldan", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "iaea-fec-2025",
        "title": "Accessing Stable Operational Windows in K-DEMO: A Stability Assessment Workflow for Conceptual Pilot Plant Design",
        "authors": ["Jaemyoung Lee", "Jaebeom Cho", "M. S. Cha", "S. J. Hahn", "C. Hansen"],
        "formats": ["Poster"],
    },
    {
        "conference": "iaea-fec-2025",
        "title": "New Understanding of Resonant Layer Response via Extended MHD",
        "authors": ["Jong-Kyu Park", "Yeongsun Lee", "J. Waybright", "N. C. Logan"],
        "author_note": (
            "(in collaboration with the International Tokamak Physics Activity Topical Group on MHD, "
            "Disruptions and Control)"
        ),
        "formats": ["Poster", "Oral"],
    },
    {
        "conference": "aapps-dpp-2025",
        "title": (
            "Investigation of Radial Electric Field Effects on Global Neoclassical Transport and "
            "Neoclassical Viscosity Torque in Three-Dimensional Magnetic fields"
        ),
        "authors": ["Seungho Lee", "Shinsuke Satake", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "mhd-stability-2025",
        "title": "Quasi-symmetric optimization of 3D magnetic perturbations",
        "authors": [
            "Jong-Kyu Park",
            "Gwang-Geun Seo",
            "Sungjun Han",
            "Seahyun Jo",
            "Junyoung Jang",
            "SeongMoo Yang",
        ],
        "formats": ["Oral"],
    },
    {
        "conference": "mhd-stability-2025",
        "title": "Kinetic stability of negative-triangularity plasmas",
        "authors": ["Sunjae Lee", "Jaebeom Cho", "O. Nelson", "C. Paz-Soldan", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "disruptions-workshop-2025",
        "title": "Effect of binary nature of inelastic collisions on primary generation of runaway electrons in tokamak",
        "authors": ["Yeongsun Lee", "Pavel Aleynikov", "Jong-Kyu Park"],
        "formats": ["Oral", "Focused session"],
    },
    {
        "conference": "eps-plasma-2025",
        "title": "Development of an IMAS-Compliant Integrated Data Analysis Platform for VEST Tokamak",
        "authors": [
            "Hong-Sik Yun",
            "Sunjae Lee",
            "Laurent Jung",
            "Jaemyoung Lee",
            "Gunwoo Nam",
            "Gwang-Geun Seo",
            "VEST Teams",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "iter-school-2025",
        "title": "Development of an IMAS-Compliant Integrated Data Analysis Platform for VEST Tokamak",
        "authors": [
            "Hong-Sik Yun",
            "Sunjae Lee",
            "Laurent Jung",
            "Jaemyoung Lee",
            "Gunwoo Nam",
            "Gwang-Geun Seo",
            "VEST Teams",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "kfe-uk-workshop-2025",
        "title": "Stellarator optimization: Quasi-symmetry & 3D-modular coil design.",
        "authors": ["Taegeun Jeong", "Jong-Kyu Park"],
        "formats": ["Scheduled presentation"],
    },
    {
        "conference": "ifpc-2025",
        "title": "TRANSP Applications to Understand 3D Field Physics in KSTAR",
        "authors": [
            "Sungjun Han",
            "Gwang-Geun Seo",
            "Jisung Kang",
            "Seahyun Jo",
            "Wonki Hong",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "ifpc-2025",
        "title": "Validation of QSMP-RMP Transition and Prospective QSMP studies on VEST",
        "authors": [
            "Gwang-Geun Seo",
            "Sungjun Han",
            "Gunwoo Nam",
            "Yunho Jung",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "ifpc-2025",
        "title": "Global Neoclassical Transport Analysis in Various Stellarator Configurations Using FORTEC-3D",
        "authors": [
            "Seungho Lee",
            "Taegeun Jeong",
            "Junyoung Jang",
            "Shinsuke Satake",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "ifpc-2025",
        "title": "Effect of fast ions on fusion burning conditions",
        "authors": ["Junsang Hwang", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2025",
        "title": "Stellarator Coil Optimization through Automated Hyperparameter Tuning",
        "authors": ["Jonghyeon Ko", "Taegeun Jeong", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2025",
        "title": (
            "Understanding of Magnetic Island Formation due to Resonant Magnetic Perturbations "
            "with Nonlinear MHD Simulation"
        ),
        "authors": [
            "Seahyun Jo",
            "Andreas Kleiner",
            "Sungjun Han",
            "Gunyoung Park",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2025",
        "title": "Development of an Integrated Data Analysis Platform for VEST (Versatile Experiment Spherical Torus) Tokamak",
        "authors": [
            "Sunjae Lee",
            "Hong-Sik Yun",
            "TERZOLO Laurent",
            "Gunwoo NAM",
            "Gwang-Geun Seo",
            "Jaemyoung Lee",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "kps-spring-2025",
        "title": "Leveraging Quasi-symmetry between Tokamaks and Stellarators",
        "authors": ["Jong-Kyu Park"],
        "represented_group": "3DST group",
        "author_note": "in SNU and KSTAR",
        "formats": ["Oral"],
    },
    {
        "conference": "ishw-2024",
        "title": "Optimizing Multiple Quasi-Symmetries in a Single Stellarator Device",
        "authors": [
            "Taegeun Jeong",
            "Junyoung Jang",
            "Jaebeom Cho",
            "D. Panici",
            "Rahul Gaur",
            "R. Conlin",
            "Caoxiang Zhu",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "ifpc-2024",
        "title": "Investigating Basic Profiles and Equilibria for K-DEMO",
        "authors": [
            "Jaebeom Cho",
            "Jaemyoung Lee",
            "Min-Soo Cha",
            "Christopher Hansen",
            "Sungjun Han",
            "Jong-Kyu Park",
        ],
        "formats": ["Poster"],
    },
    {
        "conference": "ifpc-2024",
        "title": "Analytic Representation of Fusion Yield and Its Application",
        "authors": ["Junsang Hwang", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
    {
        "conference": "ifpc-2024",
        "title": "Optimizing Multiple Quasi-Symmetries in a Single Stellarator Device",
        "authors": ["Taegeun Jeong", "Junyoung Jang", "R. Conlin", "D. Panici", "Caoxiang Zhu", "Jong-Kyu Park"],
        "formats": ["Poster"],
    },
]

PUBLICATIONS = [
    {
        "title": "Revised error field assessment in KSTAR with profile diagnostics of resonant field penetration",
        "authors": "Gwang-Geun Seo, Seongjun Han, J. Kim, Yeongsun Lee, S. M. Yang, J. W. Juhn, and Jong-Kyu Park",
        "member_authors": {
            "gwang-geun-seo": "Gwang-Geun Seo",
            "sungjun-han": "Seongjun Han",
            "yeongsun-lee": "Yeongsun Lee",
        },
        "year": "2026",
        "journal": "Nuclear Fusion",
        "source": "https://doi.org/10.1088/1741-4326/aeac69",
    },
    {
        "title": "Robustness of quasi-symmetry along parametric boundary variation",
        "authors": "T. Jeong, J. Jang, D. Panici, R. Gaur, H. Liu, R. Conlin, C. Zhu, E. Kolemen, and J.-K. Park",
        "member_authors": {"taegeun-jeong": "T. Jeong", "junyoung-jang": "J. Jang"},
        "year": "2025",
        "journal": "Plasma Physics and Controlled Fusion",
        "source": "https://doi.org/10.1088/1361-6587/adf6e1",
    },
    {
        "title": "Developing an IMAS-compatible platform for the university-scale tokamak VEST and its application to operating characteristics analysis",
        "authors": (
            "Hong-Sik Yun, Sunjae Lee, Laurent Jung, Jae-Myoung Lee, Gunwoo Nam, Gwang-Geun Seo, "
            "Jongmin Lee, Y. S. Hwang, Jong-Kyu Park, and the VEST Team"
        ),
        "member_authors": {
            "hong-sik-yun": "Hong-Sik Yun",
            "sunjae-lee": "Sunjae Lee",
            "jaemyoung-lee": "Jae-Myoung Lee",
            "gwang-geun-seo": "Gwang-Geun Seo",
        },
        "year": "2025",
        "journal": "Plasma Physics and Controlled Fusion",
        "source": "https://doi.org/10.1088/1361-6587/ae1b6a",
    },
    {
        "title": "Investigation of resonant layer response in electron viscosity regime",
        "authors": "Yeongsun Lee, Jace Waybright, and Jong-Kyu Park",
        "member_authors": {"yeongsun-lee": "Yeongsun Lee"},
        "year": "2025",
        "journal": "Physics of Plasmas",
        "source": "https://pubs.aip.org/aip/pop/article/32/9/094501/3363941/Investigation-of-resonant-layer-response-in",
    },
    {
        "title": "Real-time organic scintillator neutron spectrum unfolding using a deep learning approach and data generated from TRIASSIC and MCNP",
        "authors": (
            "Beomkyu Kwon, Junsang Hwang, Jaehyo Kim, Ill-Hyuk Han, Soobin Lim, Rin Choi, "
            "Mun Seong Cheon, Yong-Su Na, Jong-Kyu Park, and Geehyun Kim"
        ),
        "member_authors": {"junsang-hwang": "Junsang Hwang"},
        "year": "2026",
        "journal": "Nuclear Engineering and Technology",
        "source": "https://doi.org/10.1016/j.net.2025.104035",
    },
    {
        "title": "Collision operator for electron runaway in cold weakly ionised plasmas",
        "authors": "Yeongsun Lee, Pavel Aleynikov, Peter de Vries, Jong-Kyu Park, and Yong-Su Na",
        "member_authors": {"yeongsun-lee":"Yeongsun Lee"},
        "year": "2026",
        "journal": "Journal of Plasma Physics",
        "citation": "2026 · Journal of Plasma Physics 92, E32",
        "source": "https://doi.org/10.1017/S0022377826101329",
    },
    {
        "title": (
            "Non-thermal electron cyclotron emission during runaway plateau in tokamak disruptions from a "
            "highly anisotropic dielectric tensor"
        ),
        "authors": "Yeongsun Lee, Kikyung Park, Tchanou Park, Gunsu Yun, Yong-Su Na, and Jong-Kyu Park",
        "member_authors": {"yeongsun-lee":"Yeongsun Lee","tchanou-park":"Tchanou Park"},
        "year": "2026",
        "journal": "Physics of Plasmas",
        "citation": "2026 · Physics of Plasmas 33, 092109",
        "source": "https://doi.org/10.1063/5.0341622",
    },
    {
        "title": (
            "Self-consistent modelling and qualitative comparison of mildly relativistic runaway electron "
            "dynamics with a closed flux surface formation model during tokamak startup"
        ),
        "authors": (
            "Yeongsun Lee, H.-T. Kim, P.C. de Vries, P. Aleynikov, J. Lee, K. Park, Tchanou Park, J. Gwak, G. "
            "Nam, W. I. Jeong, K.-D. Lee, J.-G. Bak, J. Jang, J.-W. Juhn, Y.-S. Lee, J.-K. Park, and Y.-S. Na"
        ),
        "member_authors": {"yeongsun-lee":"Yeongsun Lee","tchanou-park":"Tchanou Park"},
        "year": "2026",
        "journal": "arXiv preprint",
        "citation": "2026 · arXiv:2604.27395 · Submitted to Nuclear Fusion (under revision)",
        "source": "https://arxiv.org/abs/2604.27395",
    },
    {
        "title": "Quantum Kinetics of Fast-Electron Inelastic Collisions in Partially-Ionized Plasmas",
        "authors": "Yeongsun Lee, Pavel Aleynikov, and Jong-Kyu Park",
        "member_authors": {"yeongsun-lee":"Yeongsun Lee"},
        "year": "2026",
        "journal": "arXiv preprint",
        "citation": "2026 · arXiv:2603.18715",
        "source": "https://arxiv.org/abs/2603.18715",
    },
    {
        "title": (
            "Resonant Layer Responses to Non-Axisymmetric Magnetic Perturbations in Two-Fluid, Drift-MHD Regimes"
        ),
        "authors": "Yeongsun Lee, Jong-Kyu Park, Jace Waybright, and Yong-Su Na",
        "member_authors": {"yeongsun-lee":"Yeongsun Lee"},
        "year": "2025",
        "journal": "51st EPS Conference on Plasma Physics",
        "citation": "2025 · 51st EPS Conference on Plasma Physics · Proceedings, pp. 564–567",
        "source": "https://collaborate.princeton.edu/en/publications/resonant-layer-responses-to-non-axisymmetric-magnetic-perturbatio/",
    },
    {
        "title": (
            "Modelling of mildly relativistic runaway electrons: Development of reduced-kinetic model and "
            "validation in KSTAR Ohmic startup"
        ),
        "authors": (
            "Yeongsun Lee, P.C. de Vries, P. Aleynikov, H.-T. Kim, J. Lee, J. Gwak, K. Park, G. Nam, J. Jang, "
            "J.-K. Park, and Y.-S. Na"
        ),
        "member_authors": {"yeongsun-lee":"Yeongsun Lee"},
        "year": "2025",
        "journal": "30th IAEA Fusion Energy Conference",
        "citation": "2025 · 30th IAEA Fusion Energy Conference · Conference preprint",
        "source": "https://conferences.iaea.org/event/392/papers/35789/files/14030-_2025FEC__MODELLING_OF_MILDLY_RELATIVISTIC_RUNAWAY_ELECTRONS__DEVELOPMENT_OF_REDUCED_KINETIC_MODEL_AND_VALIDATION_IN_KSTAR_OHMIC_STARTUP.pdf",
    },
    {
        "title": "Ion shielding effects on the resonant boundary layer response to magnetic perturbations",
        "authors": "Jace C. Waybright, Yeongsun Lee, and Jong-Kyu Park",
        "member_authors": {"yeongsun-lee":"Yeongsun Lee"},
        "year": "2026",
        "journal": "arXiv preprint",
        "citation": "2026 · arXiv:2604.10278 · Submitted to Physical Review Letters (under revision)",
        "source": "https://arxiv.org/abs/2604.10278",
    },
]
