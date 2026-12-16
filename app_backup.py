
from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Tannu Jangra | Data Analyst Portfolio</title>

    <style>

.home h2 {
    color: #00e6c3;
    font-size: 26px;
    margin-top: 8px;
}

.home p {
    max-width: 650px;
    line-height: 1.8;
}

.home-skills {
    color: #00e6c3;
    font-weight: bold;
    margin-top: 20px;
}

.home-buttons {
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
    margin-top: 25px;
}

.home-buttons .btn {
    margin-top: 0;
}

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            scroll-behavior: smooth;
        }

        body {
            font-family: Arial, sans-serif;
            background: #0b1120;
            color: white;
            line-height: 1.6;
        }

        header {
            background: #111c30;
            padding: 20px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: sticky;
            top: 0;
            z-index: 100;
        }

        header h2 {
            color: #00e6c3;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-left: 20px;
            font-size: 14px;
        }

        nav a:hover {
            color: #00e6c3;
        }

        section {
            padding: 75px 10%;
        }

        .home {
            min-height: 85vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .home h1 {
            font-size: 55px;
            margin: 15px 0;
        }

        .home h1 span {
            color: #00e6c3;
        }

        .home h3 {
            color: #b7c5d9;
            font-size: 23px;
        }

        .home p {
            color: #b7c5d9;
            max-width: 650px;
            margin-top: 15px;
        }

        .btn {
            display: inline-block;
            background: #00e6c3;
            color: #07111d;
            padding: 12px 24px;
            border-radius: 6px;
            text-decoration: none;
            margin-top: 25px;
            font-weight: bold;
        }

        .btn:hover {
            background: white;
        }

        .heading {
            color: #00e6c3;
            font-size: 35px;
            margin-bottom: 25px;
        }

        .about-box {
            background: #15233b;
            padding: 30px;
            border-radius: 12px;
        }

        .about-box p {
            color: #c5d0df;
        }

        .skills-container,
        .projects-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
        }

        .card {
            background: #15233b;
            padding: 25px;
            border-radius: 10px;
            border: 1px solid #263852;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-7px);
            border-color: #00e6c3;
        }

        .card h3 {
            color: #00e6c3;
            margin-bottom: 12px;
        }

        .card p {
            color: #c5d0df;
            font-size: 14px;
        }

/* SKILLS CARD IMPROVEMENTS */

.skills-container .card {
    background: #112b3c;
    border: 1px solid #00e6c3;
    border-radius: 15px;
    padding: 28px;
    transition: 0.3s ease;
}

.skills-container .card:hover {
    transform: translateY(-8px);
    box-shadow: 0 0 15px rgba(0, 230, 195, 0.25);
}

.skills-container .card h3 {
    font-size: 20px;
    margin-bottom: 15px;
}

.skills-container .card p {
    line-height: 1.8;
}


        .education-item {
            background: #15233b;
            padding: 25px;
            margin-bottom: 20px;
            border-left: 4px solid #00e6c3;
            border-radius: 8px;
        }

        .education-item p {
            color: #c5d0df;
        }

        .contact {
            text-align: center;
            background: #15233b;
            border-radius: 12px;
        }

        .contact p {
            margin: 12px;
            color: #c5d0df;
        }

        .contact a {
            color: #00e6c3;
            text-decoration: none;
        }

        footer {
            text-align: center;
            padding: 20px;
            background: #111c30;
            color: #b7c5d9;
        }

        @media(max-width: 700px) {
            header {
                flex-direction: column;
                gap: 15px;
            }

            nav {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 12px;
            }

            nav a {
                margin: 0;
            }

            .home h1 {
                font-size: 38px;
            }

            section {
                padding: 55px 7%;
            }
        }

/* PROJECTS SECTION */

.projects-intro {
    color: #b7c5d9;
    margin-bottom: 30px;
    line-height: 1.7;
}

.project-card {
    display: flex;
    flex-direction: column;
    min-height: 260px;
}

.project-label {
    color: #00e6c3;
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 15px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.project-card h3 {
    font-size: 20px;
}

.project-card p {
    line-height: 1.8;
    margin-bottom: 20px;
}

.project-tech {
    color: #00e6c3;
    font-size: 13px;
    font-weight: bold;
    margin-top: auto;
    padding-top: 15px;
}


/* ===== PREMIUM HOME SECTION ===== */

.home {
    min-height: auto;
    padding: 65px 5% 35px;
    overflow: hidden;
}

.home-layout {
    display: grid;
    grid-template-columns: 1fr 1fr;
    align-items: center;
    gap: 25px;
    max-width: 1400px;
    margin: auto;
}

.home-content {
    position: relative;
    z-index: 2;
}

.home-content h3 {
    color: #c5a0ff;
    font-size: 23px;
}

.home-content h1 {
    color: #ffffff;
    font-size: clamp(42px, 5vw, 68px);
    line-height: 1.15;
    margin: 12px 0;
}

.home-content h1 span {
    color: #00e6c3;
}

.home-content h2 {
    color: #c5a0ff;
    font-size: 27px;
    margin: 12px 0;
}

.home-content p {
    color: #d0d6e5;
    font-size: 16px;
    line-height: 1.8;
    margin: 18px 0;
}

.home-skills {
    color: #00e6c3 !important;
    font-weight: 600;
}

.home-buttons {
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 25px;
}

.home-cta {
    display: inline-block;
    text-decoration: none;
    padding: 13px 25px;
    border-radius: 30px;
    border: 1px solid #00e6c3;
    color: #ffffff;
    font-weight: 600;
    transition: 0.3s;
}

.home-cta.primary {
    background: #00d9bd;
    color: #071323;
}

.home-cta:hover {
    transform: translateY(-4px);
    box-shadow: 0 0 20px rgba(0, 230, 195, 0.35);
}

/* ===== 3D GLOBE ===== */


.globe-container {
    position: relative;
    width: 100%;
    max-width: 340px;
    height: 320px;
    margin: auto;
    background: radial-gradient(
        circle,
        rgba(116, 49, 190, 0.15),
        transparent 70%
    );
}

#skills-globe {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
}

#skills-globe canvas {
    display: block;
    width: 100%;
    height: 100%;
}

.globe-label {
    position: absolute;
    z-index: 3;
    padding: 10px 16px;
    color: #e0caff;
    background: rgba(30, 17, 54, 0.85);
    border: 1px solid rgba(166, 100, 255, 0.65);
    border-radius: 11px;
    font-size: 13px;
    font-weight: 600;
    box-shadow: 0 0 20px rgba(153, 75, 255, 0.22);
    backdrop-filter: blur(10px);
    animation: globeFloat 3s ease-in-out infinite;
}

.label-sql {
    top: 8%;
    left: 2%;
}

.label-excel {
    top: 19%;
    right: 0;
    animation-delay: .5s;
}

.label-powerbi {
    top: 49%;
    right: 0;
    animation-delay: 1s;
}

.label-python {
    bottom: 12%;
    left: 3%;
    animation-delay: 1.5s;
}

@keyframes globeFloat {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-9px);
    }
}

/* ===== STATISTICS CARDS ===== */

.stats-container {
    max-width: 1400px;
    margin: 35px auto 0;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
}

.stat-card {
    background: rgba(25, 17, 55, 0.75);
    border: 1px solid rgba(142, 83, 220, 0.45);
    border-radius: 17px;
    padding: 22px 12px;
    text-align: center;
    transition: 0.3s;
}

.stat-card:hover {
    border-color: #00e6c3;
    transform: translateY(-5px);
}

.stat-card h2 {
    font-size: 32px;
    color: #00e6c3;
    margin-bottom: 7px;
}

.stat-card p {
    color: #cbd1e3;
    font-size: 14px;
    margin: 0;
}

/* ===== RESPONSIVE DESIGN ===== */

@media(max-width: 900px) {

    .home-layout {
        grid-template-columns: 1fr;
    }

    .globe-container {
        height: 420px;
    }

    .stats-container {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media(max-width: 500px) {

    .home {
        padding: 40px 5% 25px;
    }

    .home-content h1 {
        font-size: 42px;
    }

    .globe-container {
        height: 350px;
    }

    .stats-container {
        gap: 10px;
    }

    .stat-card {
        padding: 18px 8px;
    }

    .stat-card h2 {
        font-size: 25px;
    }

    .stat-card p {
        font-size: 12px;
    }
}

    </style>
</head>

<body>

<header>
    <h2>Tannu.</h2>

    <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#skills">Skills</a>
        <a href="#projects">Projects</a>
        <a href="#education">Education</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<!-- HOME SECTION -->

<section class="home" id="home">

    <div class="home-layout">

        <!-- LEFT SIDE: INTRODUCTION -->

        <div class="home-content">

            <h3>Hello, I'm</h3>

            <h1>
                Tannu <span>Jangra</span>
            </h1>

            <h2>Aspiring Data Analyst</h2>

            <p>
                I am pursuing my Bachelor of Computer Applications
                from Indira Gandhi University and learning Data Analytics.

                I am passionate about working with Excel, Python,
                SQL and Power BI. I enjoy cleaning data, solving
                problems and creating meaningful reports.
            </p>

            <p class="home-skills">
                Excel | Python | SQL | Power BI | Pandas | NumPy
            </p>

            <div class="home-buttons">

                <a href="#projects"
                   class="home-cta primary">
                    View My Projects →
                </a>

                <a href="#contact"
                   class="home-cta">
                    Contact Me
                </a>

            </div>

        </div>

        <!-- RIGHT SIDE: 3D GLOBE -->

        <div class="globe-container">

            <div id="skills-globe"></div>

            <div class="globe-label label-sql">
                SQL
            </div>

            <div class="globe-label label-excel">
                Excel
            </div>

            <div class="globe-label label-powerbi">
                Power BI
            </div>

            <div class="globe-label label-python">
                Python
            </div>

        </div>

    </div>

    <!-- STATISTICS -->

    <div class="stats-container">

        <div class="stat-card">
            <h2>7+</h2>
            <p>Practice Projects</p>
        </div>

        <div class="stat-card">
            <h2>6+</h2>
            <p>Technical Skills</p>
        </div>

        <div class="stat-card">
            <h2>5+</h2>
            <p>Tools & Technologies</p>
        </div>

        <div class="stat-card">
            <h2>1+</h2>
            <p>Years of Learning</p>
        </div>

    </div>

</section>


<!-- ABOUT SECTION -->

<section id="about">

    <h2 class="heading">About Me</h2>

    <div class="about-box">

        <p>
            I am a BCA student and an aspiring Data Analyst
            based in Gurugram, Haryana.

            Currently, I am receiving Data Analytics training
            from Zillionstech IT Institute, Rewari.

            I am developing my technical skills in Excel,
            Python, SQL, MySQL, Pandas and NumPy.

            My goal is to use data to solve real-world problems
            and create useful business insights.

        </p>

    </div>

</section>


<!-- SKILLS SECTION -->

<section id="skills">

    <h2 class="heading">My Skills</h2>

    <div class="skills-container">

        <div class="card">
            <h3>Microsoft Excel</h3>
            <p>
                Data Cleaning, Formatting, Sorting,
                Filtering, Formulas, PivotTables and Charts.
            </p>
        </div>

        <div class="card">
            <h3>Python</h3>
            <p>
                Functions, Loops, Conditional Statements,
                File Handling and Tkinter.
            </p>
        </div>

        <div class="card">
            <h3>SQL & MySQL</h3>
            <p>
                CRUD Operations, Joins, Primary Keys,
                Foreign Keys and Relationships.
            </p>
        </div>

        <div class="card">
            <h3>Libraries</h3>
            <p>
                Pandas and NumPy.
            </p>
        </div>

        <div class="card">
            <h3>Power BI</h3>
            <p>
                Basic familiarity with Business Intelligence
                and data visualization.
            </p>
        </div>

        <div class="card">
            <h3>Tools</h3>
            <p>
                Jupyter Notebook, VS Code,
                MySQL Workbench, Git and GitHub.
            </p>
        </div>

    </div>

</section>



<!-- PROJECTS SECTION -->

<section id="projects">

    <h2 class="heading">My Projects</h2>

    <p class="projects-intro">
        Here are some of my practical projects and learning experiences
        in Data Analytics, Python and SQL.
    </p>

    <div class="projects-container">

        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>Excel Data Cleaning</h3>
            <p>
                Practised removing duplicates, handling blank cells,
                correcting formats and organizing spreadsheet data.
            </p>
            <div class="project-tech">
                Excel | Data Cleaning | Formatting
            </div>
        </div>

        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>Excel Sales Dashboard</h3>
            <p>
                Used formulas, PivotTables, filters and charts
                to summarize sales data and understand business performance.
            </p>
            <div class="project-tech">
                Excel | PivotTables | Charts
            </div>
        </div>

        <div class="card project-card">
    <span class="project-label">Excel Data Analysis</span>
    <h3>Product Sales & Regional Analysis</h3>
    <p>
        Analyzed 1,500 sales records to understand
        product performance and regional sales.
    </p>
    <div class="project-tech">
        Excel | Data Analysis | Reporting
    </div>
</div>



        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>Python ATM Simulation</h3>
            <p>
                Created an ATM program with PIN verification,
                balance enquiry, withdrawal and deposit options.
            </p>
            <div class="project-tech">
                Python | Functions | Conditions
            </div>
            <a href="YOUR_GITHUB_REPOSITORY_LINK"
   class="home-cta primary"
   target="_blank">
    View on GitHub
</a>
    
        </div>

        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>Python Calculator</h3>
            <p>
                Developed a calculator using functions
                and conditional statements to perform calculations.
            </p>
            <div class="project-tech">
                Python | Functions | Operators
            </div>
        </div>

        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>Python Banking Application</h3>
            <p>
                Practised checking balance, depositing money,
                withdrawing money and changing PIN.
            </p>
            <div class="project-tech">
                Python | Functions | Dictionaries
            </div>
        </div>

        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>MySQL Database Practice</h3>
            <p>
                Created database tables and practised joins,
                relationships and data retrieval queries.
            </p>
            <div class="project-tech">
                MySQL | SQL | Joins
            </div>
        </div>

        <div class="card project-card">
            <span class="project-label">Practice Project</span>
            <h3>Student Management System</h3>
            <p>
                Explored a Python Tkinter project for adding,
                viewing, updating and deleting student records.
            </p>
            <div class="project-tech">
                Python | Tkinter | CRUD
            </div>
        </div>

    </div>

</section>



<!-- EDUCATION SECTION --> 
<section id="education">

    <h2 class="heading">Education & Training</h2>

    <div class="education-item">

        <h3>Bachelor of Computer Applications (BCA)</h3>

        <p>Indira Gandhi University (IGU)</p>

        <p>2023 – Present</p>

    </div>

    <div class="education-item">

        <h3>Data Analytics Training</h3>

        <p>Zillionstech IT Institute, Rewari</p>

        <p>2026 – Present (Ongoing)</p>

    </div>

</section>


<!-- CONTACT SECTION -->

<section id="contact" class="contact">

    <h2 class="heading">Contact Me</h2>

    <p>
        I am open to learning opportunities,
        internships and entry-level opportunities.
    </p>

    <p>
        Email:
        <a href="mailto:tannujangra48@gmail.com">
            tannujangra48@gmail.com
        </a>
    </p>

    <p>
        Phone: 9671361250
    </p>

    <p>
        LinkedIn:
        <a href="https://www.linkedin.com/in/tannu-jangra-b3a967304/"
           target="_blank">
            Visit My LinkedIn
        </a>
    </p>

    <a href="mailto:tannujangra48@gmail.com" class="btn">
        Send Me an Email
    </a>

</section>


<footer>

    <p>© 2026 Tannu Jangra | Data Analyst Portfolio</p>

</footer>

<!-- THREE.JS LIBRARY -->

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<!-- 3D GLOBE ANIMATION -->

<script>

(function () {

    const container = document.getElementById("skills-globe");

    if (!container || !window.THREE) {
        console.error("Three.js or globe container not found.");
        return;
    }

    // SCENE

    const scene = new THREE.Scene();

    const camera = new THREE.PerspectiveCamera(
        42,
        container.clientWidth / container.clientHeight,
        0.1,
        100
    );

    camera.position.z = 5.8;

    // RENDERER

    const renderer = new THREE.WebGLRenderer({
        alpha: true,
        antialias: true
    });

    renderer.setPixelRatio(
        Math.min(window.devicePixelRatio, 2)
    );

    renderer.setSize(
        container.clientWidth,
        container.clientHeight
    );

    container.appendChild(renderer.domElement);

    // MAIN GLOBE

    const globe = new THREE.Group();

    scene.add(globe);

    // GLOW TEXTURE

    const glowCanvas = document.createElement("canvas");

    glowCanvas.width = 64;
    glowCanvas.height = 64;

    const ctx = glowCanvas.getContext("2d");

    const gradient = ctx.createRadialGradient(
        32, 32, 0,
        32, 32, 32
    );

    gradient.addColorStop(0, "rgba(255,255,255,1)");
    gradient.addColorStop(0.25, "rgba(220,175,255,0.9)");
    gradient.addColorStop(0.6, "rgba(155,80,255,0.3)");
    gradient.addColorStop(1, "rgba(100,40,255,0)");

    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, 64, 64);

    const glowTexture = new THREE.CanvasTexture(glowCanvas);

    // PARTICLE SPHERE

    const positions = [];

    const totalParticles = 1600;
    const radius = 1.35;

    for (let i = 0; i < totalParticles; i++) {

        const phi = Math.acos(
            1 - 2 * (i + 0.5) / totalParticles
        );

        const theta =
            Math.PI * (1 + Math.sqrt(5)) * i;

        const x =
            radius * Math.sin(phi) * Math.cos(theta);

        const y =
            radius * Math.sin(phi) * Math.sin(theta);

        const z =
            radius * Math.cos(phi);

        positions.push(x, y, z);
    }

    const geometry = new THREE.BufferGeometry();

    geometry.setAttribute(
        "position",
        new THREE.Float32BufferAttribute(positions, 3)
    );

    const particleMaterial = new THREE.PointsMaterial({

        color: 0xc58aff,

        size: 0.055,

        map: glowTexture,

        transparent: true,

        opacity: 0.95,

        blending: THREE.AdditiveBlending,

        depthWrite: false

    });

    const particleSphere = new THREE.Points(
        geometry,
        particleMaterial
    );

    globe.add(particleSphere);

    // SUBTLE INNER GLOW

    const coreGeometry = new THREE.SphereGeometry(
        1.25, 32, 32
    );

    const coreMaterial = new THREE.MeshBasicMaterial({

        color: 0x923bdb,

        transparent: true,

        opacity: 0.045,

        side: THREE.BackSide

    });

    globe.add(
        new THREE.Mesh(coreGeometry, coreMaterial)
    );

    // ORBITAL RINGS

    function createOrbit(radius, rotationX, rotationY) {

        const points = [];

        for (let i = 0; i <= 240; i++) {

            const angle =
                (i / 240) * Math.PI * 2;

            points.push(
                new THREE.Vector3(
                    radius * Math.cos(angle),
                    radius * Math.sin(angle),
                    0
                )
            );

        }

        const ringGeometry =
            new THREE.BufferGeometry().setFromPoints(points);

        const ringMaterial = new THREE.LineBasicMaterial({

            color: 0xb979ff,

            transparent: true,

            opacity: 0.55

        });

        const ring = new THREE.Line(
            ringGeometry,
            ringMaterial
        );

        ring.rotation.set(rotationX, rotationY, 0);

        globe.add(ring);

        return ring;
    }

    const ring1 = createOrbit(1.75, 1.1, 0.3);

    const ring2 = createOrbit(1.9, 0.4, 1.2);

    const ring3 = createOrbit(1.85, 1.8, 0.8);

    // FLOATING GLOWING NODES

    const nodeGeometry = new THREE.SphereGeometry(
        0.045, 16, 16
    );

    const nodeMaterial = new THREE.MeshBasicMaterial({
        color: 0xe3c1ff
    });

    const nodes = [];

    for (let i = 0; i < 4; i++) {

        const node = new THREE.Mesh(
            nodeGeometry,
            nodeMaterial
        );

        globe.add(node);

        nodes.push(node);
    }

    // BACKGROUND STARS

    const starPositions = [];

    for (let i = 0; i < 180; i++) {

        starPositions.push(
            (Math.random() - 0.5) * 7,
            (Math.random() - 0.5) * 6,
            (Math.random() - 0.5) * 2
        );

    }

    const starGeometry = new THREE.BufferGeometry();

    starGeometry.setAttribute(
        "position",
        new THREE.Float32BufferAttribute(starPositions, 3)
    );

    const starMaterial = new THREE.PointsMaterial({

        color: 0xb98aff,

        size: 0.025,

        map: glowTexture,

        transparent: true,

        opacity: 0.7,

        depthWrite: false

    });

    const stars = new THREE.Points(
        starGeometry,
        starMaterial
    );

    scene.add(stars);

    // ANIMATION

    const clock = new THREE.Clock();

    function animate() {

        requestAnimationFrame(animate);

        const time = clock.getElapsedTime();

        // Rotate globe
        globe.rotation.y = time * 0.17;

        globe.rotation.x =
            Math.sin(time * 0.25) * 0.12;

        // Rotate rings
        ring1.rotation.z = time * 0.12;

        ring2.rotation.z = -time * 0.09;

        ring3.rotation.y += 0.001;

        // Rotate stars slowly
        stars.rotation.y = time * 0.012;

        // Move glowing nodes
        nodes.forEach((node, i) => {

            const angle =
                time * 0.7 + i * Math.PI / 2;

            node.position.set(
                1.75 * Math.cos(angle),
                0.8 * Math.sin(angle),
                0.65 * Math.sin(angle)
            );

        });

        renderer.render(scene, camera);
    }

    animate();

    // RESPONSIVE RESIZING

    window.addEventListener("resize", function () {

        const width = container.clientWidth;

        const height = container.clientHeight;

        camera.aspect = width / height;

        camera.updateProjectionMatrix();

        renderer.setSize(width, height);

    });

})();

</script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(html)


if __name__ == "__main__":
    app.run(debug=True)
