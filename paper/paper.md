---
title: 'tscvki-montecarlo: a minimal Monte Carlo integrator for teaching reproducible research software'
tags:
  - Python
  - Monte Carlo integration
  - research software engineering
  - teaching
authors:
  - name: Lorenzo Schena
    affiliation: 1
  - name: Francisco Torres Herrador
    affiliation: 1
  - name: Miguel A. Mendez
    affiliation: 1
affiliations:
  - name: von Karman Institute for Fluid Dynamics, Belgium
    index: 1
date: 11 December 2026
bibliography: paper.bib
---

# Summary

`tscvki-montecarlo` estimates two-dimensional integrals over regions defined implicitly
by a level-set function $g(x, y) \geq 0$. It draws $n$ uniform samples in a bounding
rectangle $R$, keeps the fraction $q$ that falls inside the region $\Omega$, and estimates

$$\int_\Omega f\,\mathrm{d}A \approx q\,A(R)\,\bar{f},$$

where $\bar{f}$ is the mean of $f$ over the accepted samples [@metropolis1949].

# Statement of need

The package is deliberately small. It is the test bench of the *Tools for Scientific
Computing* course at the von Karman Institute, where students use it to practise version
control, code review, continuous integration, documentation and packaging [@wilson2017].
The repository is set up as a template that students can reuse in their own research code.

# Acknowledgements

We thank the students of the Research Master programme who contributed through pull requests.

# References
