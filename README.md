# SeamGuard Omni

A garment inspector can use machine settings, sensor traces and images to investigate skipped stitches, open seams, fabric damage and uneven stitching.

**Academic team project · B.M.S. College of Engineering · Kaveri K K and team**

## How the prototype works

| Stage | Evidence | Decision |
| --- | --- | --- |
| Before sewing | Fabric and machine settings | Compare defect risks under different settings |
| During sewing | Sensor sequences | Flag unusual behaviour for inspection |
| After sewing | Images | Classify and locate visible defects |
| Review | Technical manuals | Check suggestions against retrieved passages |

The prototype supports human review. It does not control machinery.

## Results from the team experiments

| Task | Method | Metric | Result |
| --- | --- | --- | ---: |
| Sensor anomaly detection | Stacking | Average precision | 0.8429 |
| Process risk prediction | Stacking | Macro AP | 0.3918 |
| Multimodal prediction | Modality dropout | Macro AP | 0.4837 |
| Image classification | MobileNetV3 | Accuracy | 19.58% |
| Defect localisation | YOLO11s | mAP at IoU 0.50 | 26.36% |
| Manual assistant | Retrieval-augmented generation | Cases passed | 44/46 |

The real datasets did not pair machine settings, telemetry and images from the same seam. The team used simulated records for paired experiments. Performance on unfamiliar fabrics limits the use of image predictions without human inspection.

## Run the standalone example

The script calculates average precision for a small set of invented sensor anomaly scores. A false alarm near the top of the list lowers precision. This is a separate illustration of one part of the project. It does not run the original application or reproduce the full experiments.

With Python 3.10 or later, open a terminal in this folder and run the following command. The example needs no packages or network connection.

```bash
python demo.py
```

### Example output

```text
Average precision on sample data = 0.806
```
