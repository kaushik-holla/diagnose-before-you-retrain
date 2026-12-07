# Slide-Ready Experimental Results (`RESULTS.md`)

All numbers below were generated programmatically from `notebooks/01_end_to_end_walkthrough.ipynb` with fixed seed `SEED = 2026`.

## 1. Dataset & Business Framing
- **Primary Dataset:** UCI Default of Credit Card Clients (ID: `350`, DOI: `10.24432/C55S3H`, CC BY 4.0, Taiwan 2005)
- **Rows / Features:** `30,000` cardholders, `23` raw features + `14` engineered = `37` total features, `0` missing values
- **Base Default Rate:** `22.1200%` (`6,636` defaults / `30,000` total)
- **Cost Assumptions:** `COST_FP = 1.0`, `COST_FN = 4.0` → `t* = 0.2000` (M8 shift: `COST_FN = 8.0` → `t* = 0.1111`)
- **Risk-Team Capacity:** `833` accounts/month (`1.2x` median normal flags `694.0` out of `2,000`/month; `0 / 200` null months exceed capacity)

## 2. Stage 4 — Test Set Scorecard (`n = 3,000`, `t* = 0.20`)
| model | roc_auc | brier | ece_ew_15 | ece_em_15 | flag_rate | cost_per_1k |
| --- | --- | --- | --- | --- | --- | --- |
| LogReg (Raw) | 0.7528 | 0.1419 | 0.0177 | 0.0191 | 0.3380 | 516.6667 |
| LogReg + Platt | 0.7528 | 0.1419 | 0.0154 | 0.0189 | 0.3450 | 517.0000 |
| LogReg + Isotonic | 0.7511 | 0.1420 | 0.0180 | 0.0266 | 0.2983 | 523.6667 |
| HGB (Raw) | 0.7729 | 0.1371 | 0.0297 | 0.0261 | 0.3570 | 510.6667 |
| HGB + Platt | 0.7729 | 0.1373 | 0.0278 | 0.0284 | 0.3670 | 514.0000 |
| HGB + Isotonic | 0.7706 | 0.1381 | 0.0286 | 0.0286 | 0.3470 | 505.6667 |

**Shipped Model:** `HGB + Isotonic`

## 3. Stage 5 — Empirical Noise Bands & ECE Noise Floor (`200` Pre-Deployment TEST Bootstraps, `n = 2,000`/mo)
| metric | p05 | p50 | p95 | p975 |
| --- | --- | --- | --- | --- |
| n_flags | 663.9500 | 694.0000 | 729.0500 | 738.1250 |
| cost_per_1k | 471.4750 | 504.5000 | 541.0000 | 547.6375 |
| roc_auc | 0.7495 | 0.7722 | 0.7904 | 0.7955 |
| base_rate | 0.2070 | 0.2210 | 0.2375 | 0.2405 |
| ece_ew_15 | 0.0253 | 0.0344 | 0.0457 | 0.0479 |
| ece_above_thresh | 0.0243 | 0.0456 | 0.0662 | 0.0702 |
| min_median_ratio | 0.9026 | 0.9775 | 1.0000 | 1.0000 |
| max_feature_ks | 0.0306 | 0.0400 | 0.0539 | 0.0591 |

### Empirical ECE Noise Floor by Binning
| ece_binning | p05 | p50 | p95 | p975 |
| --- | --- | --- | --- | --- |
| ece_ew_10 | 0.0186 | 0.0278 | 0.0376 | 0.0395 |
| ece_ew_15 | 0.0253 | 0.0344 | 0.0457 | 0.0479 |
| ece_ew_20 | 0.0232 | 0.0323 | 0.0431 | 0.0461 |
| ece_em_10 | 0.0207 | 0.0290 | 0.0416 | 0.0433 |
| ece_em_15 | 0.0267 | 0.0349 | 0.0458 | 0.0473 |
| ece_em_20 | 0.0303 | 0.0392 | 0.0499 | 0.0508 |
| ece_above_thresh | 0.0243 | 0.0456 | 0.0662 | 0.0702 |

## 4. Stage 6 — 200-Rerun Incident Verification
| month | med_flags | pct_over_cap | med_cost_1k | cost_vs_null | med_auc | pct_auc_in_band | med_ece15 | med_ece_hi | med_bill_ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M3 | 682.0000 | 0.0000 | 493.0000 | -0.0228 | 0.7821 | 0.7600 | 0.0240 | 0.0383 | 0.9646 |
| M4 | 763.0000 | 0.0000 | 505.0000 | 0.0010 | 0.7347 | 0.1050 | 0.0663 | 0.0979 | 0.0010 |
| M5 | 846.5000 | 0.7250 | 721.5000 | 0.4301 | 0.7814 | 0.8100 | 0.1518 | 0.1648 | 0.9435 |
| M6 | 437.0000 | 0.0000 | 510.7500 | 0.0124 | 0.7833 | 0.7100 | 0.0434 | 0.1242 | 0.9697 |
| M8 | 681.0000 | 0.0000 | 787.0000 | 0.5600 | 0.7827 | 0.7300 | 0.0236 | 0.0369 | 0.9575 |
| M9 | 680.5000 | 0.0000 | 515.5000 | 0.0218 | 0.7419 | 0.2600 | 0.0445 | 0.1056 | 0.9597 |
| M10 | 685.0000 | 0.0000 | 535.7500 | 0.0619 | 0.7030 | 0.0000 | 0.0649 | 0.1676 | 0.9703 |
| M11 | 680.0000 | 0.0000 | 551.5000 | 0.0932 | 0.6580 | 0.0000 | 0.0859 | 0.2270 | 0.9591 |
| M12 | 685.0000 | 0.0000 | 569.5000 | 0.1288 | 0.6136 | 0.0000 | 0.1024 | 0.2771 | 0.9702 |

### M8–M12 Recalibration-Masking Twist (Canonical Run)
| month | auc_raw | auc_recal | ece_raw | ece_recal | cost_raw | cost_recal |
| --- | --- | --- | --- | --- | --- | --- |
| 8.0000 | 0.8114 | 0.8114 | 0.0160 | 0.0160 | 444.5000 | 444.5000 |
| 9.0000 | 0.7282 | 0.7282 | 0.0546 | 0.0533 | 542.5000 | 542.5000 |
| 10.0000 | 0.7043 | 0.7043 | 0.0549 | 0.0211 | 538.0000 | 527.0000 |
| 11.0000 | 0.6702 | 0.6702 | 0.0794 | 0.0401 | 543.0000 | 536.5000 |
| 12.0000 | 0.6267 | 0.6267 | 0.1031 | 0.0400 | 557.5000 | 544.5000 |

## 5. Stage 7 — `diagnose()` Accuracy (`200` Reruns)
| month | expected_response | accuracy_200_reruns | top_predicted | top_share |
| --- | --- | --- | --- | --- |
| M3 | do_nothing | 0.9900 | do_nothing | 0.9900 |
| M4 | fix_pipeline | 1.0000 | fix_pipeline | 1.0000 |
| M5 | prior_correct | 1.0000 | prior_correct | 1.0000 |
| M6 | recalibrate | 0.9900 | recalibrate | 0.9900 |
| M8 | adjust_threshold | 1.0000 | adjust_threshold | 1.0000 |
| M9 | retrain | 0.5950 | retrain | 0.5950 |
| M10 | retrain | 1.0000 | retrain | 1.0000 |
| M11 | retrain | 1.0000 | retrain | 1.0000 |
| M12 | retrain | 1.0000 | retrain | 1.0000 |

### Strategy Regret vs. Oracle (Cost / 1,000 above Oracle, Disjoint Eval)
| incident | diagnosed_action | oracle_cost | regret_do_nothing | regret_blind_2k | regret_blind_rolling_12k | regret_diagnosed | se_blind_rolling | se_diagnosed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M3: False Alarm | do_nothing | 502.8375 | 0.0000 | 31.6875 | 4.9000 | 0.0000 | 2.6954 | 0.0000 |
| M4: Pipeline Bug (post-fix) | fix_pipeline | 505.3875 | 5.9000 | 129.2750 | 4.0750 | 0.0000 | 3.2889 | 0.0000 |
| M5: Economic Shock | prior_correct | 518.3375 | 208.2500 | 49.6500 | 174.3375 | 0.0000 | 6.1340 | 0.0000 |
| M6: Cal Drift (Hi-Tier) | recalibrate | 497.6625 | 15.9500 | 25.9250 | 11.4875 | 0.5125 | 3.1462 | 1.9880 |
| M8: Cost Shift (FN 4->8) | adjust_threshold | 679.5000 | 141.9500 | 163.5000 | 130.5125 | 0.0000 | 7.2284 | 0.0000 |
| M12: Concept Drift | retrain | 483.1500 | 100.1875 | 43.5375 | 79.3750 | 43.5375 | 3.1825 | 3.0688 |

### Recalibration History-Window Ablation (`1 vs. 2 vs. 3` Months)
| scenario | months_history | n_labelled | platt_cost_1k | iso_cost_1k | platt_ece15 | iso_ece15 |
| --- | --- | --- | --- | --- | --- | --- |
| Sudden Shift (M6: only last 1 mo post-shift) | 1 | 2000 | 498.8450 | 496.2150 | 0.0261 | 0.0239 |
| Sudden Shift (M6: only last 1 mo post-shift) | 2 | 4000 | 503.7750 | 503.4300 | 0.0315 | 0.0257 |
| Sudden Shift (M6: only last 1 mo post-shift) | 3 | 6000 | 500.5000 | 499.6200 | 0.0339 | 0.0250 |
| Stationary New Regime (all months M6) | 1 | 2000 | 499.0650 | 499.6700 | 0.0265 | 0.0238 |
| Stationary New Regime (all months M6) | 2 | 4000 | 497.3700 | 494.9700 | 0.0244 | 0.0205 |
| Stationary New Regime (all months M6) | 3 | 6000 | 501.9100 | 500.6250 | 0.0239 | 0.0209 |

## 6. Stage 8 — Real-World Epilogue (`ACSIncome` CA 2014 → 2018, `SEX` & `RAC1P` Dropped)
| setting | base_rate | mean_pred | roc_auc | ece_ew_15 | cost_per_1k |
| --- | --- | --- | --- | --- | --- |
| 2014 Test (Baseline) | 0.3534 | 0.3584 | 0.8970 | 0.0154 | 332.5000 |
| 2018 Eval — No Intervention | 0.4107 | 0.3698 | 0.8938 | 0.0411 | 333.7333 |
| 2018 Eval — Prior Correction | 0.4107 | 0.4111 | 0.8938 | 0.0102 | 331.0667 |
| 2018 Eval — Platt Recalibration | 0.4107 | 0.4273 | 0.8938 | 0.0173 | 331.8667 |
| 2018 Eval — Retrain (5k 2018) | 0.4107 | 0.4203 | 0.8904 | 0.0120 | 331.4667 |

## 7. Saved Figures Inventory (`figures/`)
- `figures/stage4_test_reliability.png` (196.5 KB)
- `figures/stage5_null_monitoring.png` (290.4 KB)
- `figures/stage6_incident_timeline.png` (305.8 KB)
- `figures/stage6_m6_calibration_drift.png` (130.8 KB)
- `figures/stage6_recal_masking.png` (119.8 KB)
- `figures/stage7_recal_history_window.png` (96.5 KB)
- `figures/stage7_regret_comparison.png` (79.1 KB)
- `figures/stage8_acs_epilogue.png` (147.0 KB)
