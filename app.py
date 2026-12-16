<<<<<<< HEAD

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
            font-family: Inter, "Segoe UI", Arial, sans-serif;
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

        .contact .btn {
            color: #07111d;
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

.project-dashboard {
    background: #111c30;
    border: 1px solid #263852;
    border-radius: 12px;
    margin: 30px 0;
    padding: 24px;
}

.project-dashboard-header {
    align-items: center;
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    justify-content: space-between;
    margin-bottom: 18px;
}

.project-dashboard-header h3 {
    color: #00e6c3;
    font-size: 23px;
}

.project-result-count {
    color: #b7c5d9;
    font-size: 14px;
}

.project-stats-grid {
    display: grid;
    gap: 12px;
    grid-template-columns: repeat(6, minmax(0, 1fr));
    margin-bottom: 20px;
}

.project-stat {
    background: #15233b;
    border: 1px solid #263852;
    border-radius: 9px;
    padding: 14px 10px;
    text-align: center;
}

.project-stat strong {
    color: #00e6c3;
    display: block;
    font-size: 24px;
}

.project-stat span {
    color: #c5d0df;
    font-size: 12px;
}

.project-controls {
    align-items: center;
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
}

.project-search-input {
    background: #0b1120;
    border: 1px solid #40516b;
    border-radius: 8px;
    color: white;
    flex: 1 1 220px;
    font: inherit;
    min-height: 43px;
    padding: 9px 12px;
}

.project-search-input:focus,
.project-filter-button:focus-visible {
    border-color: #00e6c3;
    outline: 2px solid rgba(0, 230, 195, 0.3);
    outline-offset: 2px;
}

.project-filter-buttons {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.project-filter-button {
    background: #15233b;
    border: 1px solid #40516b;
    border-radius: 20px;
    color: #d0d6e5;
    cursor: pointer;
    font: inherit;
    padding: 8px 13px;
}

.project-filter-button:hover,
.project-filter-button.active {
    background: #00d9bd;
    border-color: #00d9bd;
    color: #071323;
}

.project-card[hidden] {
    display: none !important;
}

.project-no-results {
    color: #c5d0df;
    padding: 18px 0;
}

.sr-only {
    clip: rect(0, 0, 0, 0);
    clip-path: inset(50%);
    height: 1px;
    overflow: hidden;
    position: absolute;
    white-space: nowrap;
    width: 1px;
}

.project-card {
    background: linear-gradient(155deg, #17263e 0%, #111c30 100%);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 16px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.16);
    display: flex;
    flex-direction: column;
    min-height: 100%;
    overflow: hidden;
    padding: 18px;
    transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
}

.projects-container {
    align-items: stretch;
    gap: 24px;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr));
}

.project-card:hover {
    border-color: rgba(0, 230, 195, 0.72);
    box-shadow: 0 20px 42px rgba(0, 0, 0, 0.28), 0 0 22px rgba(0, 230, 195, 0.08);
    transform: translateY(-6px);
}

.project-preview {
    aspect-ratio: 16 / 9;
    background: #101c34;
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 12px;
    display: block;
    margin-bottom: 16px;
    object-fit: cover;
    transition: transform 0.35s ease, border-color 0.35s ease;
    width: 100%;
}

.project-card:hover .project-preview {
    border-color: rgba(0, 230, 195, 0.48);
    transform: scale(1.01);
}

.project-label {
    align-self: flex-start;
    background: rgba(0, 230, 195, 0.08);
    border: 1px solid rgba(0, 230, 195, 0.2);
    border-radius: 999px;
    color: #00e6c3;
    font-size: 11px;
    font-weight: bold;
    margin-bottom: 12px;
    padding: 5px 9px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

.project-card h3 {
    color: #f3f7fc;
    font-size: 19px;
    line-height: 1.35;
    margin-bottom: 8px;
}

.project-card p {
    color: #c5d0df;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 16px;
}

.project-tech {
    color: #00e6c3;
    border-top: 1px solid rgba(148, 163, 184, 0.15);
    font-size: 12px;
    font-weight: bold;
    margin-top: auto;
    padding-top: 13px;
}

.project-card .project-github-link {
    align-items: center;
    align-self: flex-start;
    background: #10253a;
    border: 1px solid rgba(0, 230, 195, 0.4);
    border-radius: 999px;
    color: #d5fff9;
    display: inline-flex;
    font-size: 12px;
    font-weight: 600;
    gap: 6px;
    margin-top: 14px;
    padding: 7px 11px;
    text-decoration: none;
    transition: background 0.2s ease, color 0.2s ease, transform 0.2s ease;
}

.project-card .project-github-link:focus-visible {
    outline: 2px solid #00e6c3;
    outline-offset: 3px;
}

.project-card .project-github-link:hover {
    background: #00d9bd;
    color: #071323;
    transform: translateY(-2px);
}

.project-github-icon {
    align-items: center;
    display: inline-flex;
    font-size: 13px;
    height: 14px;
    justify-content: center;
    line-height: 1;
    width: 14px;
}

@media(max-width: 1000px) {
    .project-stats-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }
}

@media(max-width: 700px) {
    .project-dashboard {
        padding: 18px;
    }

    .project-controls {
        align-items: stretch;
        flex-direction: column;
    }

    .project-search-input {
        flex-basis: auto;
        width: 100%;
    }

    .projects-container {
        gap: 18px;
        grid-template-columns: 1fr;
    }

    .project-stats-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .project-card {
        padding: 16px;
    }
}

@media(prefers-reduced-motion: reduce) {
    .project-card,
    .project-preview,
    .project-card .project-github-link {
        transition: none;
    }

    .project-card:hover,
    .project-card:hover .project-preview,
    .project-card .project-github-link:hover {
        transform: none;
    }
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

/* Reference-inspired dark theme with a warm gradient accent. */
:root {
    color-scheme: dark;
    --page: #090909;
    --surface: #111111;
    --surface-raised: #171717;
    --line: rgba(255, 255, 255, 0.1);
    --muted: #a3a3a3;
    --accent-orange: #ff9a24;
    --accent-pink: #e94e9b;
    --accent-gradient: linear-gradient(110deg, #ff9a24, #e94e9b);
}

body {
    background: var(--page);
    color: #f5f5f5;
}

header {
    background: rgba(9, 9, 9, 0.94);
    border-bottom: 1px solid var(--line);
    justify-content: flex-end;
    padding: 18px 8%;
    backdrop-filter: blur(14px);
}

header h2 {
    background: var(--accent-gradient);
    background-clip: text;
    color: transparent;
    font-size: 25px;
    -webkit-background-clip: text;
}

nav a {
    color: #d4d4d4;
    transition: color 0.2s ease;
}

nav a:hover,
nav a:focus-visible {
    color: var(--accent-orange);
}

section {
    padding: 82px 10%;
}

.home {
    background: radial-gradient(ellipse at 50% 28%, rgba(233, 78, 155, 0.08), transparent 62%);
    min-height: auto;
    padding: 82px 5% 46px;
    position: relative;
}

.home-layout {
    align-items: center;
    gap: 30px;
    grid-template-columns: minmax(0, 1fr) 340px;
    max-width: 1100px;
    position: relative;
}

.home-content {
    margin: 0;
    max-width: 900px;
    position: relative;
    text-align: left;
    z-index: 2;
}

.home-content h3 {
    color: var(--accent-orange);
    font-size: 22px;
    letter-spacing: 0.02em;
}

.home-content h1 {
    font-size: clamp(48px, 7vw, 78px);
    letter-spacing: -0.045em;
}

.home-content h1 span {
    background: var(--accent-gradient);
    background-clip: text;
    color: transparent;
    -webkit-background-clip: text;
}

.home-content h2 {
    color: var(--accent-orange);
    font-size: clamp(24px, 3vw, 32px);
}

.home-content p {
    color: #bdbdbd;
    margin: 18px 0;
    max-width: 780px;
}

.home-skills {
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid var(--line);
    border-radius: 999px;
    color: #f2f2f2 !important;
    display: inline-block;
    padding: 8px 14px;
}

.home-buttons {
    justify-content: flex-start;
    position: relative;
    z-index: 3;
}

.home-cta {
    background: rgba(255, 255, 255, 0.025);
    border: 1px solid rgba(255, 154, 36, 0.55);
    border-radius: 9px;
    color: #f5f5f5;
}

.home-cta.primary {
    background: var(--accent-gradient);
    border-color: transparent;
    color: #101010;
}

.home-cta:hover {
    box-shadow: 0 8px 28px rgba(233, 78, 155, 0.2);
}

.globe-container {
    background: radial-gradient(circle, rgba(233, 78, 155, 0.12), transparent 70%);
    height: 340px;
    margin: 0 auto;
    opacity: 1;
    pointer-events: none;
    position: relative;
    width: 340px;
    z-index: 1;
}

.globe-label {
    display: block;
}

.stats-container {
    gap: 14px;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    margin-top: 42px;
    max-width: 920px;
    position: relative;
    z-index: 2;
}

.stat-card {
    background: linear-gradient(145deg, #151515, #0e0e0e);
    border: 1px solid var(--line);
    border-radius: 13px;
    padding: 18px 12px;
}

.stat-card:hover {
    border-color: rgba(255, 154, 36, 0.7);
}

.stat-card h2 {
    color: var(--accent-orange);
}

.stat-card p {
    color: var(--muted);
}

.heading {
    color: #f5f5f5;
    font-size: clamp(29px, 4vw, 36px);
    text-align: center;
}

.heading::after {
    background: var(--accent-gradient);
    border-radius: 3px;
    content: "";
    display: block;
    height: 3px;
    margin: 12px auto 0;
    width: 48px;
}

.about-box,
.card,
.project-dashboard,
.project-stat,
.education-item,
.contact {
    background: linear-gradient(145deg, var(--surface-raised), var(--surface));
    border-color: var(--line);
}

.about-box p,
.card p,
.education-item p,
.contact p {
    color: #bdbdbd;
}

.skills-container .card {
    background: linear-gradient(145deg, var(--surface-raised), var(--surface));
    border: 1px solid var(--line);
    border-radius: 14px;
}

.skills-container .card:hover,
.card:hover {
    border-color: rgba(255, 154, 36, 0.68);
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.32);
}

.card h3,
.skills-container .card h3,
.project-dashboard-header h3 {
    color: var(--accent-orange);
}

.projects-intro {
    margin-left: auto;
    margin-right: auto;
    max-width: 700px;
    text-align: center;
}

.project-dashboard {
    border-radius: 14px;
}

.project-stat strong {
    color: var(--accent-orange);
}

.project-stat span,
.project-result-count {
    color: var(--muted);
}

.project-search-input {
    background: #0c0c0c;
    border-color: #363636;
}

.project-search-input:focus,
.project-filter-button:focus-visible {
    border-color: var(--accent-orange);
    outline-color: rgba(255, 154, 36, 0.3);
}

.project-filter-button {
    background: #171717;
    border-color: #363636;
    color: #d4d4d4;
}

.project-filter-button:hover,
.project-filter-button.active {
    background: var(--accent-gradient);
    border-color: transparent;
    color: #101010;
}

.project-card {
    background: linear-gradient(155deg, #171717, #101010);
    border-color: var(--line);
}

.project-card:hover {
    border-color: rgba(255, 154, 36, 0.7);
    box-shadow: 0 20px 42px rgba(0, 0, 0, 0.4), 0 0 22px rgba(233, 78, 155, 0.08);
}

.project-preview {
    background: #0c0c0c;
    border-color: var(--line);
}

.project-label {
    background: rgba(255, 154, 36, 0.08);
    border-color: rgba(255, 154, 36, 0.2);
    color: var(--accent-orange);
}

.project-tech {
    color: #ffc078;
}

.project-card .project-github-link {
    background: #181818;
    border-color: rgba(255, 154, 36, 0.42);
    color: #ffe2bd;
}

.project-card .project-github-link:focus-visible {
    outline-color: var(--accent-orange);
}

.project-card .project-github-link:hover {
    background: var(--accent-gradient);
    color: #101010;
}

.education-item {
    border-left-color: var(--accent-orange);
}

.contact a {
    color: var(--accent-orange);
}

.contact .btn {
    background: var(--accent-gradient);
    color: #101010;
}

footer {
    background: #070707;
    border-top: 1px solid var(--line);
    color: var(--muted);
}

nav a:focus-visible,
.home-cta:focus-visible,
.contact .btn:focus-visible {
    outline: 2px solid var(--accent-orange);
    outline-offset: 3px;
}

@media(max-width: 900px) {
    section {
        padding-left: 7%;
        padding-right: 7%;
    }

    .home-layout {
        gap: 12px;
        grid-template-columns: minmax(0, 1fr);
    }

    .home-content {
        margin: 0 auto;
        max-width: 760px;
        text-align: center;
    }

    .home-content p {
        margin-left: auto;
        margin-right: auto;
    }

    .home-buttons {
        justify-content: center;
    }

    .globe-container {
        height: 300px;
        width: 300px;
    }

    .stats-container {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media(max-width: 700px) {
    header {
        padding: 16px 6%;
    }

    .home {
        padding: 64px 7% 36px;
    }

    .home-content h1 {
        font-size: clamp(42px, 11vw, 60px);
    }

    .globe-container {
        height: 240px;
        margin: 0 auto;
        width: 240px;
    }

    .home-buttons {
        gap: 10px;
    }

    .home-cta {
        padding: 11px 18px;
    }

    .project-dashboard {
        padding: 18px;
    }
}

    </style>
</head>

<body>

<header>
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
            <h2>13</h2>
            <p>Portfolio Projects</p>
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
        Explore my projects in Excel, Python, data analytics,
        Power BI and GitHub.
    </p>

    <div class="project-dashboard" aria-labelledby="project-dashboard-title">
        <div class="project-dashboard-header">
            <h3 id="project-dashboard-title">Project Dashboard</h3>
            <p class="project-result-count" id="project-result-count" aria-live="polite">
                Showing 13 of 13 projects
            </p>
        </div>

        <div class="project-stats-grid" aria-label="Project totals">
            <div class="project-stat"><strong>13</strong><span>Total Projects</span></div>
            <div class="project-stat"><strong>3</strong><span>Excel</span></div>
            <div class="project-stat"><strong>5</strong><span>Python</span></div>
            <div class="project-stat"><strong>2</strong><span>Pandas &amp; NumPy</span></div>
            <div class="project-stat"><strong>2</strong><span>Power BI</span></div>
            <div class="project-stat"><strong>1</strong><span>GitHub</span></div>
        </div>

        <div class="project-controls">
            <label class="sr-only" for="project-search">Search projects</label>
            <input id="project-search" class="project-search-input" type="search"
                   placeholder="Search projects..." autocomplete="off">
            <div class="project-filter-buttons" role="group" aria-label="Filter projects by category">
                <button class="project-filter-button active" type="button" data-filter="all" aria-pressed="true">All</button>
                <button class="project-filter-button" type="button" data-filter="excel" aria-pressed="false">Excel</button>
                <button class="project-filter-button" type="button" data-filter="python" aria-pressed="false">Python</button>
                <button class="project-filter-button" type="button" data-filter="analytics" aria-pressed="false">Pandas &amp; NumPy</button>
                <button class="project-filter-button" type="button" data-filter="powerbi" aria-pressed="false">Power BI</button>
                <button class="project-filter-button" type="button" data-filter="github" aria-pressed="false">GitHub</button>
            </div>
        </div>
    </div>

    <div class="projects-container" id="project-list">
        <div class="card project-card" data-project-category="excel">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/excel-data-cleaning.svg') }}" alt="Illustrative Excel data cleaning preview with sample rows, a highlighted issue and a summary chart" loading="lazy" decoding="async">
            <span class="project-label">Excel | Data Cleaning</span>
            <h3>Excel Data Cleaning Workbook</h3>
            <p>Clean a sample orders dataset by removing duplicate records, filling missing values and standardizing regions.</p>
            <div class="project-tech">Excel | Data Quality | Tables</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Excel_Data_Cleaning.xlsx" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="excel">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/excel-sales-dashboard.svg') }}" alt="Illustrative Excel sales dashboard preview with spreadsheet-style data and regional sales bars" loading="lazy" decoding="async">
            <span class="project-label">Excel | Dashboard</span>
            <h3>Excel Sales Dashboard</h3>
            <p>Explore sales performance with the existing workbook's dashboard and sales data sheets.</p>
            <div class="project-tech">Excel | Sales | Dashboard</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Online-Store-Orders.xlsx" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="excel">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/product-sales-analysis.svg') }}" alt="Illustrative product and regional sales analysis preview with product rows and a bar chart" loading="lazy" decoding="async">
            <span class="project-label">Excel | Analysis</span>
            <h3>Product Sales &amp; Regional Analysis</h3>
            <p>Analyze product performance and compare sales across regions using a 1,500-row sample workbook.</p>
            <div class="project-tech">Excel | Data Analysis | Reporting</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Product-Sales-Region.xlsx" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/atm-simulation.svg') }}" alt="Illustrative Python ATM simulation preview with account code and a balance status panel" loading="lazy" decoding="async">
            <span class="project-label">Python | ATM</span>
            <h3>ATM Simulation</h3>
            <p>Practice PIN checks, balance inquiries, deposits, withdrawals and a mini statement with a demo account.</p>
            <div class="project-tech">Python | Classes | Input Validation</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/ATM_Simulation.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>

        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/login-system.svg') }}" alt="Illustrative Python login system preview with authentication code and a hashed-password status" loading="lazy" decoding="async">
            <span class="project-label">Python | Login</span>
            <h3>Local Login System</h3>
            <p>A learning example that verifies a demo password using a salted PBKDF2 hash. Not for production authentication.</p>
            <div class="project-tech">Python | Hashing | Authentication Basics</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Python_Login_System.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/python-calculator.svg') }}" alt="Illustrative command-line calculator preview with Python calculation logic and a sample result" loading="lazy" decoding="async">
            <span class="project-label">Python | Calculator</span>
            <h3>Command-Line Calculator</h3>
            <p>Perform addition, subtraction, multiplication and division with input checks and division-by-zero handling.</p>
            <div class="project-tech">Python | Functions | Conditions</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Python_Calculator.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/banking-application.svg') }}" alt="Illustrative Python banking application preview with account actions and a balance summary" loading="lazy" decoding="async">
            <span class="project-label">Python | Banking</span>
            <h3>Banking Application</h3>
            <p>Manage a practice account with deposits, withdrawals, balance checks and an in-memory transaction history.</p>
            <div class="project-tech">Python | Classes | Transactions</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Python_Banking_Application.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="analytics">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/pandas-sales-analysis.svg') }}" alt="Illustrative Pandas sales analysis preview with a grouped revenue table and chart" loading="lazy" decoding="async">
            <span class="project-label">Pandas | Analysis</span>
            <h3>Pandas Sales Analysis</h3>
            <p>Clean sample sales records, calculate revenue and summarize results by region and product.</p>
            <div class="project-tech">Python | Pandas | Grouping</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Pandas_Sales_Analysis.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="analytics">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/numpy-statistics.svg') }}" alt="Illustrative NumPy statistics preview with a numeric array and descriptive metrics" loading="lazy" decoding="async">
            <span class="project-label">NumPy | Statistics</span>
            <h3>NumPy Sales Statistics</h3>
            <p>Calculate totals, averages, medians, minimums, maximums and standard deviation from sample sales.</p>
            <div class="project-tech">Python | NumPy | Statistics</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/NumPy_Statistics.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="powerbi">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/powerbi-sales-dashboard.svg') }}" alt="Illustrative Power BI sales dashboard preview with KPI cards and category charts" loading="lazy" decoding="async">
            <span class="project-label">Power BI | Starter Kit</span>
            <h3>Sales Performance Dashboard</h3>
            <p>Import sample sales data and DAX measures into Power BI Desktop to build a sales dashboard.</p>
            <div class="project-tech">Power BI | DAX | Sales KPIs</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/PowerBI_Sales_Dashboard_Starter.zip" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="powerbi">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/powerbi-customer-insights.svg') }}" alt="Illustrative Power BI customer insights preview with example revenue and satisfaction metrics" loading="lazy" decoding="async">
            <span class="project-label">Power BI | Starter Kit</span>
            <h3>Customer Insights Dashboard</h3>
            <p>Explore sample customer revenue, segments and satisfaction with a Power BI data and DAX starter pack.</p>
            <div class="project-tech">Power BI | DAX | Customer Analytics</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/PowerBI_Customer_Insights_Starter.zip" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="github">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/github-repository-explorer.svg') }}" alt="Illustrative GitHub repository explorer preview with repository files and activity nodes" loading="lazy" decoding="async">
            <span class="project-label">GitHub | API</span>
            <h3>GitHub Repository Explorer</h3>
            <p>Fetch and list public repositories for a chosen GitHub username using the unauthenticated public API.</p>
            <div class="project-tech">Python | GitHub API | JSON</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/GitHub_Repository_Explorer.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/student-management.svg') }}" alt="Illustrative student management preview with Python record logic and a sample table" loading="lazy" decoding="async">
            <span class="project-label">Python | Student Records</span>
            <h3>Student Management System</h3>
            <p>Add, find, update and remove student records with score validation in a simple command-line program.</p>
            <div class="project-tech">Python | Dictionaries | CRUD</div>
            <a href="https://github.com/tannujangra48-prog/tannujangra48-prog.github.io/blob/main/Python_Student_Management.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>
    </div>

    <p class="project-no-results" id="project-no-results" hidden>No projects match your search.</p>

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

<script>
(function () {
    const cards = Array.from(
        document.querySelectorAll(".project-card[data-project-category]")
    );
    const filterButtons = Array.from(
        document.querySelectorAll(".project-filter-button")
    );
    const searchInput = document.getElementById("project-search");
    const resultCount = document.getElementById("project-result-count");
    const noResults = document.getElementById("project-no-results");
    let activeCategory = "all";

    function updateProjects() {
        const query = searchInput.value.trim().toLowerCase();
        let visibleCount = 0;

        cards.forEach(function (card) {
            const matchesCategory =
                activeCategory === "all" ||
                card.dataset.projectCategory === activeCategory;
            const matchesSearch = card.textContent.toLowerCase().includes(query);
            const isVisible = matchesCategory && matchesSearch;

            card.hidden = !isVisible;
            if (isVisible) {
                visibleCount += 1;
            }
        });

        resultCount.textContent =
            "Showing " + visibleCount + " of " + cards.length + " projects";
        noResults.hidden = visibleCount > 0;
    }

    filterButtons.forEach(function (button) {
        button.addEventListener("click", function () {
            activeCategory = button.dataset.filter;
            filterButtons.forEach(function (filterButton) {
                const isActive = filterButton === button;
                filterButton.classList.toggle("active", isActive);
                filterButton.setAttribute("aria-pressed", String(isActive));
            });
            updateProjects();
        });
    });

    searchInput.addEventListener("input", updateProjects);
    updateProjects();
})();
</script>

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
=======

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
            font-family: Inter, "Segoe UI", Arial, sans-serif;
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

        .contact .btn {
            color: #07111d;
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

.project-dashboard {
    background: #111c30;
    border: 1px solid #263852;
    border-radius: 12px;
    margin: 30px 0;
    padding: 24px;
}

.project-dashboard-header {
    align-items: center;
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    justify-content: space-between;
    margin-bottom: 18px;
}

.project-dashboard-header h3 {
    color: #00e6c3;
    font-size: 23px;
}

.project-result-count {
    color: #b7c5d9;
    font-size: 14px;
}

.project-stats-grid {
    display: grid;
    gap: 12px;
    grid-template-columns: repeat(6, minmax(0, 1fr));
    margin-bottom: 20px;
}

.project-stat {
    background: #15233b;
    border: 1px solid #263852;
    border-radius: 9px;
    padding: 14px 10px;
    text-align: center;
}

.project-stat strong {
    color: #00e6c3;
    display: block;
    font-size: 24px;
}

.project-stat span {
    color: #c5d0df;
    font-size: 12px;
}

.project-controls {
    align-items: center;
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
}

.project-search-input {
    background: #0b1120;
    border: 1px solid #40516b;
    border-radius: 8px;
    color: white;
    flex: 1 1 220px;
    font: inherit;
    min-height: 43px;
    padding: 9px 12px;
}

.project-search-input:focus,
.project-filter-button:focus-visible {
    border-color: #00e6c3;
    outline: 2px solid rgba(0, 230, 195, 0.3);
    outline-offset: 2px;
}

.project-filter-buttons {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.project-filter-button {
    background: #15233b;
    border: 1px solid #40516b;
    border-radius: 20px;
    color: #d0d6e5;
    cursor: pointer;
    font: inherit;
    padding: 8px 13px;
}

.project-filter-button:hover,
.project-filter-button.active {
    background: #00d9bd;
    border-color: #00d9bd;
    color: #071323;
}

.project-card[hidden] {
    display: none !important;
}

.project-no-results {
    color: #c5d0df;
    padding: 18px 0;
}

.sr-only {
    clip: rect(0, 0, 0, 0);
    clip-path: inset(50%);
    height: 1px;
    overflow: hidden;
    position: absolute;
    white-space: nowrap;
    width: 1px;
}

.project-card {
    background: linear-gradient(155deg, #17263e 0%, #111c30 100%);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 16px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.16);
    display: flex;
    flex-direction: column;
    min-height: 100%;
    overflow: hidden;
    padding: 18px;
    transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
}

.projects-container {
    align-items: stretch;
    gap: 24px;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr));
}

.project-card:hover {
    border-color: rgba(0, 230, 195, 0.72);
    box-shadow: 0 20px 42px rgba(0, 0, 0, 0.28), 0 0 22px rgba(0, 230, 195, 0.08);
    transform: translateY(-6px);
}

.project-preview {
    aspect-ratio: 16 / 9;
    background: #101c34;
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 12px;
    display: block;
    margin-bottom: 16px;
    object-fit: cover;
    transition: transform 0.35s ease, border-color 0.35s ease;
    width: 100%;
}

.project-card:hover .project-preview {
    border-color: rgba(0, 230, 195, 0.48);
    transform: scale(1.01);
}

.project-label {
    align-self: flex-start;
    background: rgba(0, 230, 195, 0.08);
    border: 1px solid rgba(0, 230, 195, 0.2);
    border-radius: 999px;
    color: #00e6c3;
    font-size: 11px;
    font-weight: bold;
    margin-bottom: 12px;
    padding: 5px 9px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

.project-card h3 {
    color: #f3f7fc;
    font-size: 19px;
    line-height: 1.35;
    margin-bottom: 8px;
}

.project-card p {
    color: #c5d0df;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 16px;
}

.project-tech {
    color: #00e6c3;
    border-top: 1px solid rgba(148, 163, 184, 0.15);
    font-size: 12px;
    font-weight: bold;
    margin-top: auto;
    padding-top: 13px;
}

.project-card .project-github-link {
    align-items: center;
    align-self: flex-start;
    background: #10253a;
    border: 1px solid rgba(0, 230, 195, 0.4);
    border-radius: 999px;
    color: #d5fff9;
    display: inline-flex;
    font-size: 12px;
    font-weight: 600;
    gap: 6px;
    margin-top: 14px;
    padding: 7px 11px;
    text-decoration: none;
    transition: background 0.2s ease, color 0.2s ease, transform 0.2s ease;
}

.project-card .project-github-link:focus-visible {
    outline: 2px solid #00e6c3;
    outline-offset: 3px;
}

.project-card .project-github-link:hover {
    background: #00d9bd;
    color: #071323;
    transform: translateY(-2px);
}

.project-github-icon {
    align-items: center;
    display: inline-flex;
    font-size: 13px;
    height: 14px;
    justify-content: center;
    line-height: 1;
    width: 14px;
}

@media(max-width: 1000px) {
    .project-stats-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }
}

@media(max-width: 700px) {
    .project-dashboard {
        padding: 18px;
    }

    .project-controls {
        align-items: stretch;
        flex-direction: column;
    }

    .project-search-input {
        flex-basis: auto;
        width: 100%;
    }

    .projects-container {
        gap: 18px;
        grid-template-columns: 1fr;
    }

    .project-stats-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .project-card {
        padding: 16px;
    }
}

@media(prefers-reduced-motion: reduce) {
    .project-card,
    .project-preview,
    .project-card .project-github-link {
        transition: none;
    }

    .project-card:hover,
    .project-card:hover .project-preview,
    .project-card .project-github-link:hover {
        transform: none;
    }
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
            <h2>13</h2>
            <p>Portfolio Projects</p>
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
        Explore my projects in Excel, Python, data analytics,
        Power BI and GitHub.
    </p>

    <div class="project-dashboard" aria-labelledby="project-dashboard-title">
        <div class="project-dashboard-header">
            <h3 id="project-dashboard-title">Project Dashboard</h3>
            <p class="project-result-count" id="project-result-count" aria-live="polite">
                Showing 13 of 13 projects
            </p>
        </div>

        <div class="project-stats-grid" aria-label="Project totals">
            <div class="project-stat"><strong>13</strong><span>Total Projects</span></div>
            <div class="project-stat"><strong>3</strong><span>Excel</span></div>
            <div class="project-stat"><strong>5</strong><span>Python</span></div>
            <div class="project-stat"><strong>2</strong><span>Pandas &amp; NumPy</span></div>
            <div class="project-stat"><strong>2</strong><span>Power BI</span></div>
            <div class="project-stat"><strong>1</strong><span>GitHub</span></div>
        </div>

        <div class="project-controls">
            <label class="sr-only" for="project-search">Search projects</label>
            <input id="project-search" class="project-search-input" type="search"
                   placeholder="Search projects..." autocomplete="off">
            <div class="project-filter-buttons" role="group" aria-label="Filter projects by category">
                <button class="project-filter-button active" type="button" data-filter="all" aria-pressed="true">All</button>
                <button class="project-filter-button" type="button" data-filter="excel" aria-pressed="false">Excel</button>
                <button class="project-filter-button" type="button" data-filter="python" aria-pressed="false">Python</button>
                <button class="project-filter-button" type="button" data-filter="analytics" aria-pressed="false">Pandas &amp; NumPy</button>
                <button class="project-filter-button" type="button" data-filter="powerbi" aria-pressed="false">Power BI</button>
                <button class="project-filter-button" type="button" data-filter="github" aria-pressed="false">GitHub</button>
            </div>
        </div>
    </div>

    <div class="projects-container" id="project-list">
        <div class="card project-card" data-project-category="excel">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/excel-data-cleaning.svg') }}" alt="Illustrative Excel data cleaning preview with sample rows, a highlighted issue and a summary chart" loading="lazy" decoding="async">
            <span class="project-label">Excel | Data Cleaning</span>
            <h3>Excel Data Cleaning Workbook</h3>
            <p>Clean a sample orders dataset by removing duplicate records, filling missing values and standardizing regions.</p>
            <div class="project-tech">Excel | Data Quality | Tables</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Excel_Data_Cleaning.xlsx" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="excel">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/excel-sales-dashboard.svg') }}" alt="Illustrative Excel sales dashboard preview with spreadsheet-style data and regional sales bars" loading="lazy" decoding="async">
            <span class="project-label">Excel | Dashboard</span>
            <h3>Excel Sales Dashboard</h3>
            <p>Explore sales performance with the existing workbook's dashboard and sales data sheets.</p>
            <div class="project-tech">Excel | Sales | Dashboard</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Online-Store-Orders.xlsx" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="excel">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/product-sales-analysis.svg') }}" alt="Illustrative product and regional sales analysis preview with product rows and a bar chart" loading="lazy" decoding="async">
            <span class="project-label">Excel | Analysis</span>
            <h3>Product Sales &amp; Regional Analysis</h3>
            <p>Analyze product performance and compare sales across regions using a 1,500-row sample workbook.</p>
            <div class="project-tech">Excel | Data Analysis | Reporting</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Product-Sales-Region.xlsx" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/atm-simulation.svg') }}" alt="Illustrative Python ATM simulation preview with account code and a balance status panel" loading="lazy" decoding="async">
            <span class="project-label">Python | ATM</span>
            <h3>ATM Simulation</h3>
            <p>Practice PIN checks, balance inquiries, deposits, withdrawals and a mini statement with a demo account.</p>
            <div class="project-tech">Python | Classes | Input Validation</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/ATM_Simulation.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>

        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/login-system.svg') }}" alt="Illustrative Python login system preview with authentication code and a hashed-password status" loading="lazy" decoding="async">
            <span class="project-label">Python | Login</span>
            <h3>Local Login System</h3>
            <p>A learning example that verifies a demo password using a salted PBKDF2 hash. Not for production authentication.</p>
            <div class="project-tech">Python | Hashing | Authentication Basics</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Python_Login_System.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/python-calculator.svg') }}" alt="Illustrative command-line calculator preview with Python calculation logic and a sample result" loading="lazy" decoding="async">
            <span class="project-label">Python | Calculator</span>
            <h3>Command-Line Calculator</h3>
            <p>Perform addition, subtraction, multiplication and division with input checks and division-by-zero handling.</p>
            <div class="project-tech">Python | Functions | Conditions</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Python_Calculator.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/banking-application.svg') }}" alt="Illustrative Python banking application preview with account actions and a balance summary" loading="lazy" decoding="async">
            <span class="project-label">Python | Banking</span>
            <h3>Banking Application</h3>
            <p>Manage a practice account with deposits, withdrawals, balance checks and an in-memory transaction history.</p>
            <div class="project-tech">Python | Classes | Transactions</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Python_Banking_Application.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="analytics">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/pandas-sales-analysis.svg') }}" alt="Illustrative Pandas sales analysis preview with a grouped revenue table and chart" loading="lazy" decoding="async">
            <span class="project-label">Pandas | Analysis</span>
            <h3>Pandas Sales Analysis</h3>
            <p>Clean sample sales records, calculate revenue and summarize results by region and product.</p>
            <div class="project-tech">Python | Pandas | Grouping</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Pandas_Sales_Analysis.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="analytics">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/numpy-statistics.svg') }}" alt="Illustrative NumPy statistics preview with a numeric array and descriptive metrics" loading="lazy" decoding="async">
            <span class="project-label">NumPy | Statistics</span>
            <h3>NumPy Sales Statistics</h3>
            <p>Calculate totals, averages, medians, minimums, maximums and standard deviation from sample sales.</p>
            <div class="project-tech">Python | NumPy | Statistics</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/NumPy_Statistics.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="powerbi">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/powerbi-sales-dashboard.svg') }}" alt="Illustrative Power BI sales dashboard preview with KPI cards and category charts" loading="lazy" decoding="async">
            <span class="project-label">Power BI | Starter Kit</span>
            <h3>Sales Performance Dashboard</h3>
            <p>Import sample sales data and DAX measures into Power BI Desktop to build a sales dashboard.</p>
            <div class="project-tech">Power BI | DAX | Sales KPIs</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/PowerBI_Sales_Dashboard_Starter.zip" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="powerbi">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/powerbi-customer-insights.svg') }}" alt="Illustrative Power BI customer insights preview with example revenue and satisfaction metrics" loading="lazy" decoding="async">
            <span class="project-label">Power BI | Starter Kit</span>
            <h3>Customer Insights Dashboard</h3>
            <p>Explore sample customer revenue, segments and satisfaction with a Power BI data and DAX starter pack.</p>
            <div class="project-tech">Power BI | DAX | Customer Analytics</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/PowerBI_Customer_Insights_Starter.zip" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="github">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/github-repository-explorer.svg') }}" alt="Illustrative GitHub repository explorer preview with repository files and activity nodes" loading="lazy" decoding="async">
            <span class="project-label">GitHub | API</span>
            <h3>GitHub Repository Explorer</h3>
            <p>Fetch and list public repositories for a chosen GitHub username using the unauthenticated public API.</p>
            <div class="project-tech">Python | GitHub API | JSON</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/GitHub_Repository_Explorer.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>

        <div class="card project-card" data-project-category="python">
            <img class="project-preview" src="{{ url_for('static', filename='project-previews/student-management.svg') }}" alt="Illustrative student management preview with Python record logic and a sample table" loading="lazy" decoding="async">
            <span class="project-label">Python | Student Records</span>
            <h3>Student Management System</h3>
            <p>Add, find, update and remove student records with score validation in a simple command-line program.</p>
            <div class="project-tech">Python | Dictionaries | CRUD</div>
            <a href="https://github.com/tannujangra48-prog/taniyajangra.io/blob/main/Python_Student_Management.py" class="project-github-link" target="_blank" rel="noopener noreferrer"><span class="project-github-icon" aria-hidden="true">↗</span><span>View on GitHub</span></a>
        </div>
    </div>

    <p class="project-no-results" id="project-no-results" hidden>No projects match your search.</p>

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

<script>
(function () {
    const cards = Array.from(
        document.querySelectorAll(".project-card[data-project-category]")
    );
    const filterButtons = Array.from(
        document.querySelectorAll(".project-filter-button")
    );
    const searchInput = document.getElementById("project-search");
    const resultCount = document.getElementById("project-result-count");
    const noResults = document.getElementById("project-no-results");
    let activeCategory = "all";

    function updateProjects() {
        const query = searchInput.value.trim().toLowerCase();
        let visibleCount = 0;

        cards.forEach(function (card) {
            const matchesCategory =
                activeCategory === "all" ||
                card.dataset.projectCategory === activeCategory;
            const matchesSearch = card.textContent.toLowerCase().includes(query);
            const isVisible = matchesCategory && matchesSearch;

            card.hidden = !isVisible;
            if (isVisible) {
                visibleCount += 1;
            }
        });

        resultCount.textContent =
            "Showing " + visibleCount + " of " + cards.length + " projects";
        noResults.hidden = visibleCount > 0;
    }

    filterButtons.forEach(function (button) {
        button.addEventListener("click", function () {
            activeCategory = button.dataset.filter;
            filterButtons.forEach(function (filterButton) {
                const isActive = filterButton === button;
                filterButton.classList.toggle("active", isActive);
                filterButton.setAttribute("aria-pressed", String(isActive));
            });
            updateProjects();
        });
    });

    searchInput.addEventListener("input", updateProjects);
    updateProjects();
})();
</script>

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
>>>>>>> origin/main
