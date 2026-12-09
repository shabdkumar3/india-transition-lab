# Steel Crude-to-Finished Conversion Gap Report

This document reports a major source-data gap identified during the scientific audit of the NITI Aayog Vol. 4 steel demand methodology.

---

## 1. What Vol. 4 Explicitly States
- **Per Capita Saturation**: "assumed saturation around 450 kg/capita" (Vol. 4 p. 64). This refers to apparent **finished steel consumption** per capita.
- **Crude Steel Projections**: Crude steel production of **144.29 Mt in 2024**, **624.00 Mt in 2050**, and **821.00 Mt in 2070** (Vol. 4 p. 63 Table 3.1 & p. 64).
- **Population Milestones**: 2020 = 1,347 million, 2025 = 1,411 million, 2050 = 1,596 million, 2075 = 1,621 million (Vol. 4 Annex I).

---

## 2. What Is Not Disclosed
- **Yield Factor / Conversion**: The Vol. 4 report does **not** specify or disclose any numerical crude-to-finished steel yield factor or processing loss parameter.
- **Methodological Omission**: The report does not detail how the 450 kg finished steel/capita saturation assumption mathematically relates to the 821 Mt crude steel production target in 2070.

---

## 3. Candidate External Sources
In the absence of a Vol. 4 parameter, the following literature values are identified as candidates:
- **World Steel Association**: Global average crude-to-finished rolling yield of **$0.90 - 0.95$** depending on route scrap recycling rates and continuous casting adoption.
- **CEEW (2023)**: India-specific average metallurgical yield of **$0.91 - 0.93$** across integrated and secondary routes.

---

## 4. Required Conversion & Uncertainty
To evaluate the logistic S-curve trajectory:
\[
S_{\text{finished},t} = S_{\text{crude},t} \cdot \text{YieldFactor}
\]
Since $S_{\text{crude},2070} = \frac{821 \text{ Mt}}{1.616 \text{ B pop}} = 508.0 \text{ kg/capita}$, a yield factor $\text{YieldFactor} \geq 0.886$ results in $S_{\text{finished},2070} \geq 450.0 \text{ kg/capita}$.
If $\text{YieldFactor} \geq 0.886$, then $S_{\text{finished},2070}$ exceeds the saturation limit $S_{o,\text{finished}} = 450.0$, causing the logistic term $\ln(S_t / (S_o - S_t))$ to be mathematically undefined.

This means that to fit an S-curve using 450 kg/capita finished saturation, the yield factor must be strictly less than $0.886$. However, this mathematical constraint conflicts with the physical rolling yields ($0.90 - 0.95$) reported by WSA.
This is a core scientific contradiction in the source text.

---

## 5. Mitigation Strategy for Annual Demand Reconstruction
1. **Baseline Optimization Trajectory ($Demand_t^{\text{derived}}$)**: To avoid injecting unverified parameters or forcing the logit equation, we construct the baseline annual demand trajectory $Demand_t^{\text{derived}}$ using **Piecewise Linear Interpolation** between the three published `[V4]` crude steel production anchors (2024, 2050, 2070). This method requires no yield or saturation assumptions.
2. **Reconstruction via S-Curve**: The S-curve logistic model is kept strictly as an optional **diagnostic simulation** (`[DERIVED_DIAGNOSTIC]`). The yield factor parameter is classified as a configurable **`[PROJECT PROPOSAL]`** parameter (defaulting to null, or sensitivity-tested in Mode B), and never enters the baseline model as a source fact.
