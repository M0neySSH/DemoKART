# Estimation & Management (Unit 5)

## 1. Cost Estimation (COCOMO)
Using **Basic COCOMO** for an "Organic" mode project (small team, known environment).

**Metrics**:
-   Lines of Code (LOC): ~430
-   KLOC: 0.43

**Effort ($E$)**:
$$ E = a(KLOC)^b $$
For Organic: $a=2.4, b=1.05$
$$ E = 2.4 * (0.43)^{1.05} \approx 1.0 \text{ Person-Months} $$

*Note: Since this is a micro-project, COCOMO overestimates. Real effort is ~4 hours.*

## 2. Software Maintenance
-   **Corrective**: Fixing bugs (e.g., Input Validation added in v2).
-   **Adaptive**: Porting to Windows/Linux (handled by `os.system` checks).
-   **Perfective**: Adding QR Code generation.

## 3. Configuration Management
-   **Version Control**: Git.
-   **Change Control**: All changes approved via Implementation Plan.
