# RedWing Robotics Website

A static multi-page frontend project presenting robotics team activities, design, programming, building, marketing, sponsors, and product information.

**[Live website](https://supreets2008.github.io/Redwing-tech/index.html)** · [Engineering case study](https://supreets2008.github.io/engineering-portfolio/projects/redwing.html)

[![Site links](https://github.com/SupreetS2008/Redwing-tech/actions/workflows/ci.yml/badge.svg)](https://github.com/SupreetS2008/Redwing-tech/actions/workflows/ci.yml)

## Project preview

![Redwing Robotics CAD and engineering work](https://raw.githubusercontent.com/SupreetS2008/SupreetS2008/main/assets/projects/best.jpg)

Engineering documentation from the robotics program; see the [live site](https://supreets2008.github.io/Redwing-tech/index.html) for the actual interface.

## Technology

HTML and CSS, with browser-side interaction and visual design. The site includes a landing page and dedicated pages to explain the team's engineering and outreach work.

## View locally

Open `index.html` in a current browser, then navigate to the linked sections. External fonts or third-party assets may require internet access.

This repository preserves the existing website project; it is not a robotics control system.

[Back to my engineering profile](https://github.com/SupreetS2008)

## Reproduce locally

Prerequisites: Git, Python 3.11+ (for the local static server and tests), modern browser. No API keys are required to view the site.

```sh
git clone https://github.com/SupreetS2008/Redwing-tech.git
cd Redwing-tech
python3 -m http.server 8000
```

Open http://localhost:8000. This historical website uses third-party hosted media and form services; do not submit personal details or treat the product/order page as a validated storefront.

Run the offline link/anchor regression tests with `python3 -m unittest discover -s tests -v`. These tests check internal paths; external services are not exercised.

## Lessons and next steps

This project documents robotics design and outreach through a multi-page site, with navigation and presentation built around actual team work. Next: preserve externally hosted images locally where permitted, verify links periodically, and improve accessibility. AI-assisted web development was used.
