import os
import argparse
import numpy as np
import nibabel as nib
import pandas as pd


def calculate_nodule_features(mask_path, output_csv):
    mask_img = nib.load(mask_path)
    mask = mask_img.get_fdata()

    binary_mask = mask > 0.5
    voxel_count = int(np.sum(binary_mask))

    voxel_spacing = mask_img.header.get_zooms()[:3]
    voxel_volume = voxel_spacing[0] * voxel_spacing[1] * voxel_spacing[2]
    nodule_volume_mm3 = voxel_count * voxel_volume

    coords = np.argwhere(binary_mask)

    if coords.size == 0:
        data = {
            "mask_file": [os.path.basename(mask_path)],
            "voxel_count": [0],
            "nodule_volume_mm3": [0],
            "center_z": [None],
            "center_y": [None],
            "center_x": [None],
        }
    else:
        center = coords.mean(axis=0)

        data = {
            "mask_file": [os.path.basename(mask_path)],
            "voxel_count": [voxel_count],
            "nodule_volume_mm3": [round(nodule_volume_mm3, 3)],
            "center_z": [round(center[0], 2)],
            "center_y": [round(center[1], 2)],
            "center_x": [round(center[2], 2)],
        }

    df = pd.DataFrame(data)
    df.to_csv(output_csv, index=False)

    print("Dijital ikiz raporu oluşturuldu:")
    print(df)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mask", required=True)
    parser.add_argument("--output", default="digital_twin_report.csv")
    args = parser.parse_args()

    calculate_nodule_features(args.mask, args.output)
