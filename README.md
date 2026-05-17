# 3D Lung Nodule Segmentation and Medical Digital Twin System

This project implements a deep learning based medical imaging pipeline for lung nodule segmentation and digital twin generation from volumetric CT scans using MONAI and PyTorch.

## Features

- 3D U-Net segmentation
- Volumetric CT processing
- Dice Loss training
- Digital twin report generation
- 2D overlay visualization
- 3D reconstruction using Marching Cubes

## Technologies

- Python
- PyTorch
- MONAI
- NumPy
- Nibabel
- Matplotlib

## Pipeline

CT Scan → Preprocessing → 3D U-Net → Segmentation Mask → Volume Analysis → 3D Reconstruction → Digital Twin Report

## Outputs

- Segmentation mask
- Overlay visualization
- 3D digital twin model
- Quantitative analysis report
