"""Public-facing content for the 3DST laboratory website."""

RESEARCH = [
    {
        "id": "stellarator",
        "title": "Stellarator",
        "summary": "Design three-dimensional magnetic fields and coils, and assess how well they confine plasma.",
        "overview": (
            "We optimize stellarator boundaries and coils together, then use stability and transport models to assess "
            "the resulting configurations. We are studying how one flexible device could access multiple optimized "
            "equilibria and enable direct comparisons between them."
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
        "title": "3D Tokamak",
        "summary": "Diagnose magnetic error fields and use three-dimensional perturbations to control tokamak plasmas.",
        "overview": (
            "We combine KSTAR experiments with plasma-response models to identify intrinsic error fields and "
            "understand how applied magnetic perturbations affect mode locking, island formation, and edge stability. "
            "These results inform the design of 3D coil currents for plasma control."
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
                "We use the magnetohydrodynamic (MHD) code M3D-C1 to study when the plasma screens an applied field "
                "and when the field penetrates and produces magnetic islands. Drift-MHD calculations complement these "
                "simulations by showing how rotation and electron viscosity affect the response near resonant surfaces.",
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
            ("Resonant layers in the electron-viscosity regime", "https://doi.org/10.1063/5.0288488"),
        ],
    },
    {
        "id": "reactor-design",
        "title": "CPF",
        "summary": "Use tokamak experiments and simulations to guide compact fusion pilot designs.",
        "overview": (
            "We link experimental analysis on the Versatile Experiment Spherical Torus (VEST) with equilibrium, "
            "stability, and systems modeling for pilot plant design. This helps us test whether candidate operating "
            "scenarios are consistent with the constraints of a compact device."
        ),
        "topics": ["Compact tokamaks", "Operating scenarios", "VEST", "Integrated modeling"],
        "description": (
            "We assess operating scenarios for compact tokamaks and fusion pilot plants. By linking diagnostic data, "
            "equilibrium reconstruction, stability analysis, and systems models, we can evaluate how plasma performance "
            "and engineering constraints shape a candidate design."
        ),
        "focus": [
            (
                "From VEST diagnostics to stability analysis",
                "We helped build an automated platform that stores VEST data in the Integrated Modelling and Analysis "
                "Suite (IMAS) format. It connects diagnostic processing to equilibrium reconstruction, kinetic profile "
                "fitting, and stability analysis. In the discharges studied, current-driven modes set the main stability limits.",
            ),
            (
                "Operating scenarios for compact tokamaks",
                "Free-boundary equilibrium calculations solve for the plasma shape together with the fields applied by "
                "the coils. We use these models to assess how shaping and stability constraints affect accessible "
                "operating conditions. Related work on the proposed Compact Pilot Device examines scenarios for "
                "mitigating runaway electrons.",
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
            ("Compact Pilot Device mitigation study (poster MF1P-14)", "https://www.aappsdpp.org/DPP2026/html/3contents/poster2026.html"),
            (
                "K-DEMO operating-window study (IAEA FEC)",
                "https://conferences.iaea.org/event/392/papers/36369/files/13600-_2025FEC_Accessing_Stable_Operational_Windows_in_K_DEMO__A_Stability_Assessment_Workflow_for_Conceptual_Pilot_Plant_Design.pdf",
            ),
        ],
    },
    {
        "id": "tokamak",
        "title": "Kinetics",
        "summary": "Study particle dynamics, runaway electrons, and kinetic effects on plasma stability.",
        "overview": (
            "We study how particle motion and collisions affect tokamak plasmas. Our work includes runaway electron "
            "generation during startup, runaway current and radiation during disruptions, and kinetic contributions "
            "to stability in shaped plasmas."
        ),
        "topics": ["Runaway electrons", "Startup", "Disruption diagnostics", "Kinetic stabilization"],
        "description": (
            "We develop kinetic models of how particles move, collide, and exchange energy with electromagnetic fields. "
            "This helps us interpret measurements of runaway electrons during tokamak startup and disruptions, and "
            "assess how particle dynamics influence plasma stability."
        ),
        "focus": [
            (
                "Runaway electrons at startup",
                "We study how collisions in a weakly ionized plasma can contribute to runaway electron generation during "
                "startup. Recent work incorporated a reduced kinetic model into the plasma initiation code DYON and "
                "qualitatively compared its results with radiation signals from two KSTAR startup discharges.",
            ),
            (
                "Runaway electrons during disruptions",
                "The rapid decay of plasma current during a disruption can induce an electric field that accelerates "
                "runaway electrons. We use reduced models, including a three-wire model, to study the interplay between "
                "runaway current and vertical displacement. We also model the electron cyclotron emission produced "
                "by runaway electrons during the plateau phase.",
            ),
            (
                "Kinetic effects on stability",
                "We investigate how particle motion affects the stability of large-scale modes in positive- and "
                "negative-triangularity tokamak plasmas. Ideal MHD and tearing-mode analyses help us identify the "
                "operating conditions in which kinetic effects may change the stability margin.",
            ),
        ],
        "reading": [
            ("Runaway electron generation during tokamak startup", "https://doi.org/10.1103/PhysRevLett.133.175102"),
            ("Startup modeling and KSTAR comparison (preprint)", "https://arxiv.org/abs/2604.27395"),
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
            {
                "name": "Jaemyoung Lee",
                "interest": "Resistive instabilities",
                "photo": "jaymyoung_lee.webp",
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
                "name": "Dokyung Kim",
                "interest": "MHD and computational physics",
                "photo": "dokyung_kim.webp",
            },
        ],
    },
    {
        "title": "Undergraduate researchers",
        "people": [
            {
                "name": "Yeram Kwon",
                "interest": "Computational plasma physics and stellarator optimization",
                "photo": "yeram_kwon.webp",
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
        "date": "2026-10-16",
        "title": "Hong-Sik, Jaemyoung, and Gwang-Geun received Poster Prizes at AAPPS-DPP 2026",
        "summary": "The prizes were presented on the final day of the conference in Busan, South Korea.",
    },
    {
        "date": "2026-09-29",
        "title": "Yeongsun received the inaugural Plasma and Fusion Early-Career Research Award",
        "summary": "Yeongsun presented research on runaway electrons during tokamak startup at the award symposium.",
    },
    {
        "date": "2026-09-15",
        "title": "The lab held a dinner to mark the start of the fall semester",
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
        "date": "2025-09-26",
        "title": "Seungho won a Best Poster Award at AAPPS-DPP",
        "summary": "The award was presented at the AAPPS-DPP conference in Fukuoka, Japan.",
    },
    {
        "date": "2025-09-22",
        "title": "Yeongsun received the Kunioki Mima U30 Award",
        "summary": "AAPPS-DPP recognized Yeongsun in the magnetic fusion category in Fukuoka, Japan.",
    },
    {
        "date": "2025-07-04",
        "title": "Hong-Sik won Best Poster Award at the ITER School",
        "summary": "The poster was recognized at the 2025 ITER School.",
    },
    {
        "date": "2025-06-13",
        "title": "Seungho won a Best Poster Award at IFPC",
        "summary": "The fourth International Fusion and Plasma Conference was held in Daejeon, South Korea.",
    },
    {
        "date": "2025-06-10",
        "title": "Jong-Kyu Park received an Award of Appreciation at IFPC",
        "summary": "Professor Park was recognized at the fourth IFPC in Daejeon, South Korea.",
    },
    {
        "date": "2025-05-15",
        "title": "The lab celebrated Teachers’ Day",
    },
    {
        "date": "2024-06-28",
        "title": "Taegeun won a Best Student Poster Award at IFPC",
        "summary": "The award was presented at the third International Fusion and Plasma Conference in Seoul, South Korea.",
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
