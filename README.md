# CircuitVisionBench

## Overview

CircuitVisionBench is a synthetic benchmark for Printed Circuit Board (PCB) visual reasoning, defect detection, and robustness evaluation using Python-based computer vision.

## Project Objectives

- Generate synthetic PCB images.
- Detect missing resistors and broken tracks.
- Answer visual reasoning questions.
- Evaluate performance on unseen synthetic images.
- Analyze robustness under image transformations.

## Key Features

- Component localization
- Component counting
- Spatial reasoning
- Connectivity analysis
- Defect classification
- Automated benchmark evaluation
- Robustness testing
- Research visualization

## Technologies Used

- Python
- Pillow
- Matplotlib
- Computer Vision
- Visual Question Answering
- Git

## Experimental Results

| Evaluation | Questions | Accuracy |
|---|---:|---:|
| Development Benchmark | 150 | 100% |
| Unseen Benchmark | 500 | 100% |
| Robustness Evaluation | 2500 | 75.96% |
| Overall | 3150 | 80.92% |

## Robustness Results

| Transformation | Accuracy |
|---|---:|
| Random Noise | 100% |
| Low Brightness | 6.60% |
| High Brightness | 100% |
| Gaussian Blur | 100% |
| Rotation | 73.20% |

## Dataset

- 30 development PCB images
- 100 unseen synthetic PCB images
- 500 transformed image instances
- 3150 question-answer evaluations

## Research Graphs

### Benchmark Comparison

![Benchmark](research_graphs/01_benchmark_comparison.png)

### Robustness Comparison

![Robustness](research_graphs/02_robustness_comparison.png)

### Category Accuracy

![Category Accuracy](research_graphs/03_category_accuracy.png)

### Answer Distribution

![Answer Distribution](research_graphs/04_answer_distribution.png)

## Running the Benchmark

```bash
python evaluate_benchmark.py
python evaluate_unseen.py
python evaluate_robustness.py
```

## Limitations

- Evaluation is limited to synthetic PCB images.
- The system uses predefined spatial regions and pixel thresholds.
- Low brightness and rotation reduce accuracy.
- Real-world PCB validation is required.
- No comparison with competing algorithms has been conducted.

## Future Work

- Real-world PCB image evaluation
- Adaptive thresholding
- Rotation-invariant detection
- Machine learning integration
- Expanded benchmark datasets

## Research Paper

CircuitVisionBench: A Synthetic Benchmark for PCB Visual Reasoning and Robustness Evaluation.

## Project Status

Functional research prototype with completed synthetic benchmark and robustness experiments.