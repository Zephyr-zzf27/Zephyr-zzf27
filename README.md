<p align="center">
  <a href="https://zephyr-zzf27.github.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/hero-plate-dark.svg" />
      <img src="assets/hero-plate-light.svg" alt="Zefeng Zhang — Computational Nuclear Engineering Suite" width="100%" />
    </picture>
  </a>
</p>

### Flagship Research & Engineering Works

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/iaea-3d-benchmark-solver/"><img src="assets/previews/iaea-3d-benchmark-solver.jpg" alt="IAEA-2D/3D Benchmark & Adjoint Perturbation Solver" width="100%" /></a>
      <br />
      <strong><a href="https://github.com/Zephyr-zzf27/iaea-3d-benchmark-solver"><code>iaea-3d-benchmark-solver</code></a></strong> · <a href="https://zephyr-zzf27.github.io/iaea-3d-benchmark-solver/">3D Explorer ↗</a>
      <br />
      <sub>ANL-7416 IAEA-2D (<code>+2.68 pcm</code>, <code>0.123% RMS</code>) &amp; IAEA-3D (<code>+4.68 pcm</code>, <code>AO -10.7%</code>) · Adjoint <code>0.0004 pcm</code> · 22 Tests</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/marine-smr-digital-twin/"><img src="assets/previews/marine-smr-digital-twin.jpg" alt="HEU Marine Integral PWR Ocean-Rolling Digital Twin" width="100%" /></a>
      <br />
      <strong><a href="https://github.com/Zephyr-zzf27/marine-smr-digital-twin"><code>marine-smr-digital-twin</code></a></strong> · <a href="https://zephyr-zzf27.github.io/marine-smr-digital-twin/">Marine Twin ↗</a>
      <br />
      <sub>HEU 200 MWth IPWR · Rolling <code>J₀(θ₀)</code> &amp; <code>2ω_r</code> · Crash Astern <code>MDNBR 2.72</code> · Typhoon SBO Safe · 22 Tests</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/reactor-multiphysics-control/"><img src="assets/previews/reactor-multiphysics-control.jpg" alt="Coupled Core Multiphysics Safety & Burnup" width="100%" /></a>
      <br />
      <strong><a href="https://github.com/Zephyr-zzf27/reactor-multiphysics-control"><code>reactor-multiphysics-control</code></a></strong> · <a href="https://zephyr-zzf27.github.io/reactor-multiphysics-control/">Safety Lab ↗</a>
      <br />
      <sub>10-State Stiff Radau ODE · <code>+1.20$</code> RIA Doppler Self-Termination · PID Load-Follow · 54-Mo Burnup → <code>¹³⁷Cs</code> · 24 Tests</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/neutron-montecarlo-lab/"><img src="assets/previews/neutron-montecarlo-lab.jpg" alt="Monte Carlo Neutron Transport Lab" width="100%" /></a>
      <br />
      <strong><a href="https://github.com/Zephyr-zzf27/neutron-montecarlo-lab"><code>neutron-montecarlo-lab</code></a></strong> · <a href="https://zephyr-zzf27.github.io/neutron-montecarlo-lab/">MC Simulator ↗</a>
      <br />
      <sub>Pure-Python CSG Monte Carlo · Los Alamos LA-13511 (<code>0.72σ</code>) · <code>2.25×</code> Implicit Capture VR · Shannon <code>H_src</code> · 19 Tests</sub>
    </td>
  </tr>
</table>

### Closed-Loop Nuclear Engineering Architecture (`01 ∮ → 02 σ → 03 ∇² → 04 Ω → 05 ∂T → 06 μ → 07 ⇌ → 01 ∮`)

| # | Repository | Primary Sources & Verified Quantitative Scope | Live |
| :---: | :--- | :--- | :---: |
| 01 | [`mathematical-physics-map`](https://github.com/Zephyr-zzf27/mathematical-physics-map) | **梁昆淼《数学物理方法》· Ahlfors · Arfken** — 44 bilingual nodes (28 complex + 6 threads + 10 nuclear PDEs), 249 edges & 11 SciPy theorem verifiers | [Atlas&nbsp;↗](https://zephyr-zzf27.github.io/mathematical-physics-map/) |
| 02 | [`nuclear-physics-data`](https://github.com/Zephyr-zzf27/nuclear-physics-data) | **卢希庭《原子核物理》· Krane · AME2020 · ENDF/B-VIII.0** — SEMF shell residuals, exact Voigt Doppler broadening (`²³⁸U` 6.674 eV), Watt fission & 2-group condensation | [Data&nbsp;Lab&nbsp;↗](https://zephyr-zzf27.github.io/nuclear-physics-data/) |
| 03 | [`reactor-physics-atlas`](https://github.com/Zephyr-zzf27/reactor-physics-atlas) | **谢仲生《核反应堆物理分析》· Lamarsh · Duderstadt · Keepin (1965)** — 18 bilingual chapters, 5 SciPy solvers (2G FD, 6-group kinetics, `¹³⁵Xe`) & 21 tests | [Workbench&nbsp;↗](https://zephyr-zzf27.github.io/reactor-physics-atlas/) |
| 04 | [`neutron-montecarlo-lab`](https://github.com/Zephyr-zzf27/neutron-montecarlo-lab) | **Lewis & Miller · Lux & Koblinger · Los Alamos LA-13511 · OpenMC** — CSG Monte Carlo `k_eff`, Peierls transport benchmark, implicit capture & 19 tests | [Simulator&nbsp;↗](https://zephyr-zzf27.github.io/neutron-montecarlo-lab/) |
| 05 | [`pwr-thermohydraulics-sim`](https://github.com/Zephyr-zzf27/pwr-thermohydraulics-sim) | **于平安《核反应堆热工分析》· Todreas & Kazimi · IAPWS-IF97 · Tong W-3** — HPR1000 subchannel (`MDNBR = 2.607`), LOFA/SCRAM, 8 bilingual chapters & 21 tests | [Analysis&nbsp;↗](https://zephyr-zzf27.github.io/pwr-thermohydraulics-sim/) |
| 06 | [`radiation-shielding-kit`](https://github.com/Zephyr-zzf27/radiation-shielding-kit) | **Knoll · Shultis & Faw · NIST XCOM · ANSI/ANS-6.4.3 · ICRP-74 · GB 18871** — Multi-layer γ/n shielding, Frank–Tamm Cherenkov, 7 bilingual chapters & 21 tests | [Workbench&nbsp;↗](https://zephyr-zzf27.github.io/radiation-shielding-kit/) |
| 07 | [`reactor-multiphysics-control`](https://github.com/Zephyr-zzf27/reactor-multiphysics-control) | **张建民《核反应堆控制》· Stacey · Hetrick · IAEA SSR-2/1** — 10-state stiff RIA/SLB/LOFA, PID load-following, 54-mo burnup → `¹³⁷Cs` closure & 24 tests | [Control&nbsp;Lab&nbsp;↗](https://zephyr-zzf27.github.io/reactor-multiphysics-control/) |

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/mathematical-physics-map/"><img src="assets/previews/mathematical-physics-map.jpg" alt="01 · Complex Analysis & Nuclear PDEs" width="100%" /></a>
      <br />
      <sub><a href="https://zephyr-zzf27.github.io/mathematical-physics-map/"><strong>01 · Complex &amp; Nuclear PDEs</strong>&nbsp;↗</a></sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/nuclear-physics-data/"><img src="assets/previews/nuclear-physics-data.jpg" alt="02 · Nuclear Physics & Data" width="100%" /></a>
      <br />
      <sub><a href="https://zephyr-zzf27.github.io/nuclear-physics-data/"><strong>02 · Nuclear Data &amp; Doppler</strong>&nbsp;↗</a></sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/reactor-physics-atlas/"><img src="assets/previews/reactor-physics-atlas.jpg" alt="03 · Reactor Physics Atlas" width="100%" /></a>
      <br />
      <sub><a href="https://zephyr-zzf27.github.io/reactor-physics-atlas/"><strong>03 · Reactor Physics Atlas</strong>&nbsp;↗</a></sub>
    </td>
  </tr>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/pwr-thermohydraulics-sim/"><img src="assets/previews/pwr-thermohydraulics-sim.jpg" alt="05 · PWR Thermal-Hydraulics" width="100%" /></a>
      <br />
      <sub><a href="https://zephyr-zzf27.github.io/pwr-thermohydraulics-sim/"><strong>05 · PWR Thermal-Hydraulics</strong>&nbsp;↗</a></sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/radiation-shielding-kit/"><img src="assets/previews/radiation-shielding-kit.jpg" alt="06 · Radiation Shielding & Optics" width="100%" /></a>
      <br />
      <sub><a href="https://zephyr-zzf27.github.io/radiation-shielding-kit/"><strong>06 · Radiation Shielding &amp; Optics</strong>&nbsp;↗</a></sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://zephyr-zzf27.github.io/"><img src="assets/previews/iaea-3d-benchmark-solver.jpg" alt="International Benchmarks" width="100%" /></a>
      <br />
      <sub><a href="https://zephyr-zzf27.github.io/#benchmarks"><strong>Benchmark Verification Ledger</strong>&nbsp;↗</a></sub>
    </td>
  </tr>
</table>

<p align="right">
  <sub>Harbin Engineering University · Nuclear Engineering &amp; Nuclear Technology · <a href="https://zephyr-zzf27.github.io/">zephyr-zzf27.github.io&nbsp;↗</a></sub>
</p>
