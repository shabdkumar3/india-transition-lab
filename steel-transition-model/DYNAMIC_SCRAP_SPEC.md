# DYNAMIC SCRAP SPECIFICATION (Step 9)

**Document:** DYNAMIC_SCRAP_SPEC.md  
**Status:** IMPLEMENTED & VALIDATED  
**Model label:** `Enriched Physical-Feasibility Model — Dynamic Scrap Circularity`

This document specifies the dynamic scrap circularity module implemented in `src/steel_model/scrap/` and its integration into `src/steel_model/optimization/`. 

---

## 1. Physical Stock-Flow Philosophy

To represent the circular economy of steel without double-counting material or fabricating undocumented inventories, the module uses a **pure cohort-based end-of-life (EOL) scrap formulation**.

```
Historical crude steel cohorts (1990-2023)
               +
Model-solved crude steel cohorts (2024+)
               │
               ▼
   Lifetime distribution kernel (ω)
               │
               ▼
    EOL Scrap Generation (Mt/year)
               │
               ▼
    Collection Rate (fraction)
               │
               ▼
   Collected Scrap (Mt/year)
               │
               ▼
    Processing Yield (fraction)
               │
               ▼
     Usable Domestic Scrap (Mt/year)  ──►  Bounds Scrap-EAF & other route consumption
```

Key rules:
- **Disjoint Horizons**: Production year $\tau$ can be historical ($\tau < 2024$) OR modeled ($\tau \ge 2024$), never both.
- **No Direct Stocks**: Scrap is not initialized as a single aggregate stock in use (e.g., the $1.8\text{ Gt}$ figure). The in-use stock is represented dynamically by the sum of surviving cohorts.
- **No Scrap Sharing**: Usable domestic scrap is bounded at the national level and cannot exceed the physical generation flow.

---

## 2. Core Mathematical Formulation

### 2.1 EOL Scrap Generation
The total EOL scrap generated in year $t$ is the sum of retired steel from all preceding cohorts (both historical and modeled):
$$EOLScrapGen_t = \sum_{\tau = 1990}^{2023} HistProd_{\tau} \cdot \omega(t - \tau) + \sum_{\tau = 2024}^{t-1} \left(\sum_{i \in I} ACT_{i,\tau}\right) \cdot \omega(t - \tau)$$

Where:
- $HistProd_{\tau}$: crude steel production in historical year $\tau$ (from external JPC/MoS data).
- $ACT_{i,\tau}$: crude steel production by route $i$ in model year $\tau$.
- $\omega(a)$: lifetime kernel weight at age $a = t - \tau$.

### 2.2 Usable Domestic Scrap
Raw EOL scrap undergoes collection and processing to yield usable scrap:
$$CollectedScrap_t = EOLScrapGen_t \cdot CollectionRate_t$$
$$UsableScrap_t = CollectedScrap_t \cdot ProcessingYield_t$$

### 2.3 Scrap Balance Constraint
The total scrap consumed by all steelmaking routes in year $t$ must not exceed the usable domestic scrap plus any imported scrap:
$$\sum_{i \in I} ACT_{i,t} \cdot ResourceIntensity_{i,\text{scrap},t} \le UsableScrap_t + ScrapImports_t$$

*Note: Scrap imports ($ScrapImports_t$) are configured explicitly and set to zero by default unless supported by direct external scenarios.*

---

## 3. Implementation Modules

The code is divided into focused components within `src/steel_model/scrap/`:

1. **Historical Cohorts (`cohort.py`)**:
   - Manages $HistProd_{\tau}$ for the frozen window 1990–2023.
   - Sourced years carry `EXTERNAL` provenance (JPC/MoS annual reports). Missing years carry `EXTERNAL_PENDING` (value `None`, zero EOL contribution, no fabrication).
2. **Lifetime Kernel (`lifetime.py`)**:
   - Implements $\omega(a)$. Supports two distributions:
     - `deterministic`: EOL occurs exactly at $a = lifetime\_years$.
     - `weibull`: EOL follows a Weibull PDF: $f(a) = \frac{\beta}{\eta} \left(\frac{a}{\eta}\right)^{\beta - 1} e^{-(a/\eta)^{\beta}}$.
   - Ensures $\omega(0) = 0$ (no current-year production can EOL immediately).
3. **Collection & Processing (`collection.py`)**:
   - Manages annual parameters for $CollectionRate_t$ and $ProcessingYield_t$.
   - Avoids collapsing collection and processing into a single coefficient, ensuring intermediate flows (collected scrap) are accounted for separately.
4. **Scrap Engine (`scrap_engine.py`)**:
   - Executes the vectorised cohort convolution.
   - Generates coefficients for the MILP constraint matrix.
   - Provides post-solve reporting container (`ScrapAccounting`).

---

## 4. MILP Integration & Gating

- **Mode A (Control Mode)**:
  - Dynamic scrap is **disabled**.
  - No scrap-balance constraints exist in the MILP matrix.
  - Objective value and technology activity match the Step 8 control reference exactly.
- **Mode B (Enriched Mode)**:
  - Dynamic scrap is **enabled**.
  - The scrap balance is represented as a set of linear inequality constraint rows:
    $$RES_{\text{scrap},t} - \sum_{\tau = 2024}^{t-1} \sum_{i \in I} CR_t \cdot PY_t \cdot \omega(t - \tau) \cdot ACT_{i,\tau} \le CR_t \cdot PY_t \cdot HistEOL_t + ScrapImports_t$$
  - This constraint is linear because the coefficients are computed in advance from the lifetime kernel and collection parameters, scaling the past decision variables $ACT_{i,\tau}$.
