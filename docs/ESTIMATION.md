# Estimation & Management (Unit 5)

## 1. Cost Estimation (COCOMO)
Using **Basic COCOMO** for an "Organic" mode project (small team, known environment).

**Metrics**:
-   Lines of Code (LOC): ~574 (Main Application)
-   Total Project LOC: ~616 (including tools/tests)
-   KLOC: 0.574

**Effort ($E$)**:
$$ E = a(KLOC)^b $$
For Organic: $a=2.4, b=1.05$
$$ E = 2.4 * (0.574)^{1.05} \approx 1.35 \text{ Person-Months} $$

*Note: This estimation reflects the growing complexity. Real effort remains ~4-6 hours due to RAD efficiency.*

## 2. Software Maintenance
-   **Corrective**: Fixing bugs (e.g., Input Validation added in v2).
-   **Adaptive**: Porting to Windows/Linux (handled by `os.system` checks).
-   **Perfective**: Adding QR Code generation.

## 3. Configuration Management
-   **Version Control**: Git.