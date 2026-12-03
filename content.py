"""Public-facing content for the 3DST laboratory website."""

RESEARCH = [
    {
        "id": "stellarator",
        "title": "Stellarator Optimization & Analysis",
        "summary": "Optimize three-dimensional magnetic configurations and coils, then test how well they confine plasma.",
        "description": (
            "We design stellarators that can access multiple optimized equilibria, allowing direct comparisons "
            "between different magnetic configurations. Our work connects boundary and coil optimization with "
            "stability analysis, nonlinear magnetohydrodynamics (MHD), neoclassical transport, and 3D beam tracing."
        ),
        "topics": ["Quasi-symmetry", "3D equilibrium", "Coil optimization", "Neoclassical transport"],
    },
    {
        "id": "3d-physics",
        "title": "3D Plasma Physics",
        "summary": "Investigate how non-axisymmetric fields change plasma equilibrium, stability, and transport.",
        "description": (
            "We combine modeling and experimental analysis to diagnose intrinsic error fields and study "
            "the plasma response to applied magnetic perturbations. We use tools such as M3D-C1 to examine "
            "field penetration and magnetic island formation, and optimize 3D coils for controlling MHD activity."
        ),
        "topics": ["Error fields", "Resonant magnetic perturbations", "Magnetic islands", "3D MHD"],
    },
    {
        "id": "reactor-design",
        "title": "Fusion Reactor Design",
        "summary": "Connect plasma physics with engineering design through integrated modeling and experimental data.",
        "description": (
            "We develop automated analysis for the Versatile Experiment Spherical Torus (VEST) and use "
            "free-boundary equilibrium calculations to study compact tokamaks. We also apply system-level "
            "modeling, including FUSE, to inform the design of future fusion devices such as K-DEMO."
        ),
        "topics": ["Integrated modeling", "Spherical tokamaks", "VEST", "K-DEMO"],
    },
    {
        "id": "tokamak",
        "title": "Tokamak Stability & Disruption",
        "summary": "Study the instabilities that limit tokamak operation and the physics that can inform disruption mitigation.",
        "description": (
            "We examine ideal MHD, tearing modes, and kinetic stabilization in plasmas with positive and "
            "negative triangularity. We also model runaway electrons, vertical displacement events, "
            "and their interaction with 3D resonant magnetic fields."
        ),
        "topics": ["MHD stability", "Runaway electrons", "Vertical displacement", "Disruption mitigation"],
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
            "title": "Award of Appreciation",
            "year": "2025",
            "organization": "4th International Fusion and Plasma Conference (iFPC), Daejeon",
        },
        {
            "title": "Kaul Foundation Prize for Excellence in Plasma Physics Research and Technology Development",
            "year": "2021",
            "organization": "Princeton University",
            "description": (
                "Recognized for research on how optimized three-dimensional magnetic fields "
                "can suppress edge-localized modes in tokamaks."
            ),
            "source": "https://www.pppl.gov/news/2021/trio-physicists-honored-findings-could-accelerate-harnessing-earth-power-drives-sun-and",
        },
        {
            "title": "Outstanding Reviewer Award",
            "year": "2021",
            "organization": "Plasma Physics and Controlled Fusion, IOP Publishing",
            "source": "https://publishingsupport.iopscience.iop.org/questions/plasma-physics-controlled-fusion-2021-reviewer-awards/",
        },
        {
            "title": "Outstanding Young Researcher Award",
            "year": "2011",
            "organization": "Association of Korean Physicists in America",
            "source": "https://indico.cern.ch/event/161546/contributions/236645/attachments/187367/263095/1.akpa-intro2.pdf#page=6",
        },
        {
            "title": "Early Career Award in Fusion Energy Science",
            "year": "2010",
            "organization": "U.S. Department of Energy",
            "source": "https://www.princeton.edu/news/2010/02/08/princeton-scientists-win-grants-under-new-program-tied-recovery-funding",
        },
        {
            "title": "Marshall N. Rosenbluth Outstanding Doctoral Thesis Award",
            "year": "2010",
            "organization": "American Physical Society",
            "source": "https://web.astro.princeton.edu/news/ian-ochs-wins-highly-competitive-marshall-n-rosenbluth-outstanding-doctoral-thesis-award",
        },
        {
            "title": "Excellent Graduate Student Presentation",
            "year": "2008",
            "organization": "International Sherwood Fusion Theory Conference",
        },
        {
            "title": "Honor Prize for Magna Cum Laude",
            "year": "2000",
            "organization": "Seoul National University",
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
                "interest": "Runaway electrons and resonant layer response",
                "photo": "yeongsun_lee.webp",
            },
        ],
    },
    {
        "title": "Ph.D. program",
        "people": [
            {
                "name": "Hong-Sik Yun",
                "interest": "3D MHD, IMAS, and spherical tokamaks",
                "photo": "hongsik_yun.webp",
            },
            {
                "name": "Seahyun Jo",
                "interest": "MHD and computational physics",
                "photo": "seahyun_jo.webp",
            },
            {
                "name": "Sungjun Han",
                "interest": "Transport in KSTAR with 3D field perturbations",
                "photo": "sungjun_han.webp",
            },
            {
                "name": "Jaebeom Cho",
                "interest": "Tokamak equilibrium and reactor design",
                "photo": "jaebeom_cho.webp",
            },
            {
                "name": "Junyoung Jang",
                "interest": "3D plasma instabilities",
                "photo": "junyoung_jang.webp",
            },
            {
                "name": "Seungho Lee",
                "interest": "Stellarator neoclassical transport",
                "photo": "seungho_lee.webp",
            },
        ],
    },
    {
        "title": "M.S. program",
        "people": [
            {
                "name": "Gwang-Geun Seo",
                "interest": "3D MHD, error field correction, and commercial fusion",
                "photo": "gwanggeun_seo.webp",
            },
            {
                "name": "Jaemyoung Lee",
                "interest": "Resistive instabilities",
                "photo": "jaymyoung_lee.webp",
            },
            {
                "name": "Hyun-Su Kim",
                "interest": "Vertical displacement and runaway current during disruptions",
                "photo": "hyunsu_kim.webp",
            },
            {
                "name": "Jungbien Moon",
                "interest": "Plasma guiding-center simulation",
                "photo": "jungbien_moon.webp",
            },
            {
                "name": "Tchanou Park",
                "interest": "3D beam tracing and wave–particle interactions",
                "photo": "tchanou_park.webp",
            },
            {
                "name": "Jonghyeon Ko",
                "interest": "Flexible stellarator configurations and coil design",
                "photo": "jonghyeon_ko.webp",
            },
        ],
    },
    {
        "title": "Undergraduate researchers",
        "people": [
            {
                "name": "Gwangmin Koh",
                "interest": "Stellarator–tokamak hybrids and coil optimization",
                "photo": "gwangmin_koh.webp",
            },
            {
                "name": "Jaehyun Kwak",
                "interest": "Tearing mode instabilities",
                "photo": "jaehyun_kwag.webp",
            },
            {
                "name": "Yeram Kwon",
                "interest": "Computational plasma physics and stellarator optimization",
                "photo": "yeram_kwon.webp",
            },
            {
                "name": "Dokyung Kim",
                "interest": "MHD and computational physics",
                "photo": "dokyung_kim.webp",
            },
        ],
    },
]

ALUMNI = [
    {
        "name": "Taegeun Jeong",
        "role": "M.S., 2026 · Ph.D. student at the University of Wisconsin–Madison",
        "interest": "M.S. thesis on a flexible stellarator with multiple optimized equilibria",
        "photo": "taegeun_jeong.webp",
    },
]

NEWS = [
    {
        "date": "2025-09-26",
        "title": "Seungho Lee wins a Best Poster Award at AAPPS-DPP",
        "summary": "The award was presented at the AAPPS-DPP conference in Fukuoka, Japan.",
    },
    {
        "date": "2025-09-22",
        "title": "Dr. Yeongsun Lee receives the Kunioki Mima U30 Award",
        "summary": "AAPPS-DPP recognized Dr. Lee in the magnetic fusion category in Fukuoka, Japan.",
    },
    {
        "date": "2025-07-04",
        "title": "Hong-Sik Yun wins Best Poster Award at the ITER School",
        "summary": "The poster was recognized at the 2025 ITER School.",
    },
    {
        "date": "2025-06-13",
        "title": "Seungho Lee wins a Best Poster Award at IFPC",
        "summary": "The fourth International Fusion and Plasma Conference was held in Daejeon, South Korea.",
    },
    {
        "date": "2025-06-10",
        "title": "Jong-Kyu Park receives an Award of Appreciation at IFPC",
        "summary": "Professor Park was recognized at the fourth IFPC in Daejeon, South Korea.",
    },
]

PUBLICATIONS = [
    {
        "title": "Revised error field assessment in KSTAR with profile diagnostics of resonant field penetration",
        "authors": "Gwang-Geun Seo, Seongjun Han, J. Kim, Yeongsun Lee, S. M. Yang, J. W. Juhn, and Jong-Kyu Park",
        "year": "2026",
        "journal": "Nuclear Fusion",
        "source": "https://doi.org/10.1088/1741-4326/aeac69",
    },
    {
        "title": "Robustness of quasi-symmetry along parametric boundary variation",
        "authors": "T. Jeong, J. Jang, D. Panici, R. Gaur, H. Liu, R. Conlin, C. Zhu, E. Kolemen, and J.-K. Park",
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
        "year": "2025",
        "journal": "Plasma Physics and Controlled Fusion",
        "source": "https://doi.org/10.1088/1361-6587/ae1b6a",
    },
    {
        "title": "Investigation of resonant layer response in electron viscosity regime",
        "authors": "Yeongsun Lee, Jace Waybright, and Jong-Kyu Park",
        "year": "2025",
        "journal": "Physics of Plasmas",
        "source": "https://pubs.aip.org/aip/pop/article/32/9/094501/3363941/Investigation-of-resonant-layer-response-in",
    },
]
