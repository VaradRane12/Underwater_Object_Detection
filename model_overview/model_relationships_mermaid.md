# Model Relationship Mermaid Chart

```mermaid
flowchart TB

  classDef input fill:#eef3ff,stroke:#5b7cff,stroke-width:1px,color:#1f2a44;
  classDef raw fill:#f4f7fb,stroke:#4a6480,stroke-width:1px,color:#1d2a38;
  classDef clahe fill:#eefaf4,stroke:#3a8f5e,stroke-width:1px,color:#153825;
  classDef tune fill:#fff6e8,stroke:#c27a1f,stroke-width:1px,color:#4f3008;
  classDef y11 fill:#f4efff,stroke:#7a5bbf,stroke-width:1px,color:#2f1f57;
  classDef outcome fill:#ffeef0,stroke:#cf4a5e,stroke-width:1px,color:#54161f;

  A[Dataset and local training setup]:::input
  G[Evaluation targets\nmAP50, mAP50-95, precision, recall]:::input
  A --> G

  subgraph S1[Raw baseline branch]
    direction LR
    R0[Raw baselines]:::raw
    E01[EXP_01\nYOLOv8n raw\n0.7293 / 0.4137\nP 0.807 | R 0.6401 | 100 ep]:::raw
    E04[EXP_04\nYOLOv5 raw\n0.7138 / 0.3845\nP 0.7900 | R 0.6438 | 50 ep]:::raw
    E03[EXP_03\nYOLOv8s fixed larger-image\n0.4000 / 0.2975\nP 0.4183 | R 0.4200 | 100 ep]:::raw
    R0 --> E01
    R0 --> E04
    E01 --> E03
  end

  subgraph S2[CLAHE preprocessing branch]
    direction LR
    C0[Preprocessing tests]:::clahe
    E02[EXP_02\nYOLOv8s + CLAHE\n0.7089 / 0.3985\nP 0.7512 | R 0.6462 | 50 ep]:::clahe
    E05[EXP_05\nYOLOv5 + CLAHE\n0.7081 / 0.3821\nP 0.7620 | R 0.6455 | 50 ep]:::clahe
    C0 --> E02
    C0 --> E05
  end

  subgraph S3[YOLOv8n CLAHE tuning pipeline]
    direction LR
    T0[Stage-1 hyperparameter search\nlr0, lrf, wd, warmup, mosaic, mixup, hsv, close_mosaic]:::tune
    E02A[EXP_02A\ns1_01\n0.3282 / 0.2435]:::tune
    E02B[EXP_02B\ns1_02\n0.3298 / 0.2444]:::tune
    E02C[EXP_02C\ns1_03\n0.3232 / 0.2421]:::tune
    E02D[EXP_02D\ns1_04\n0.3195 / 0.2320]:::tune
    E02E[EXP_02E\ns1_017 best search\n0.3445 / 0.2497]:::tune
    BCFG[Best config selected\nlr0 0.0130 | lrf 0.0252\nwd 0.000722 | warmup 3.789\nmosaic 0.612 | mixup 0.150]:::tune
    E02F[EXP_02F\nFinal tuned CLAHE run\n0.3580 / 0.2615\nP 0.3664 | R 0.3733 | 100 ep]:::tune
    T0 --> E02A
    T0 --> E02B
    T0 --> E02C
    T0 --> E02D
    T0 --> E02E
    E02E --> BCFG --> E02F
  end

  subgraph S4[Newer YOLO11 family]
    direction LR
    N0[Newer model family]:::y11
    E07[EXP_07\nYOLO11s final run\n0.7444 / 0.4325\nP 0.8041 | R 0.6625 | 60 ep]:::y11
    E08[EXP_08\nSmaller YOLO11 variant\n0.7200 / 0.4000\nP 0.7600 | R 0.6500 | 20 ep]:::y11
    E09[EXP_09\nYOLO11m parallel 2\n0.7469 / 0.4256\nP 0.7696 | R 0.7696 | imgsz 800]:::y11
    E10[YOLO11m parallel 4\n0.7816 / 0.4590\nP 0.7963 | R 0.7035 | imgsz 702 | batch 8]:::y11
    E11[YOLO11m parallel 7\n0.7805 / 0.4579\nP 0.7701 | R 0.7147 | imgsz 800 | batch 8]:::y11
    N0 --> E07
    N0 --> E08
    N0 --> E09
    N0 --> E10
    N0 --> E11
  end

  A --> R0
  A --> C0
  A --> T0
  A --> N0

  F[Final comparison across all experiments]:::outcome
  E01 --> F
  E04 --> F
  E03 --> F
  E02 --> F
  E05 --> F
  E02F --> F
  E07 --> F
  E08 --> F
  E09 --> F
  E10 --> F
  E11 --> F

  O1[Best overall balance: YOLO11 family\nYOLO11s is stable; YOLO11m parallel 4 has best mAP50]:::outcome
  O2[Best mAP50 run: YOLO11m parallel 4\n0.7816]:::outcome
  O3[Best mAP50-95 run: YOLO11m parallel 4\n0.4590]:::outcome
  O4[Main weakness: mAP50-95 stays below mAP50\nlocalization is harder than detection]:::outcome
  O5[Key learning: model family + tuning > preprocessing alone]:::outcome

  F --> O1
  F --> O2
  F --> O3
  F --> O4
  F --> O5
```
      N0 --> E07
